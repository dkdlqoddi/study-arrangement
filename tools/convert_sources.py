#!/usr/bin/env python3
"""
원본 강의 자료(machine_learning_for_health_science/, git 제외) → 공개용 Markdown(docs/) 변환 파이프라인.

    python3 tools/convert_sources.py                 # 전체 변환 + 인덱스 생성
    python3 tools/convert_sources.py --only week03   # 특정 주차만 변환
    python3 tools/convert_sources.py --index-only    # 변환 생략, manifest.json 기반으로 README/INDEX만 재생성
    python3 tools/convert_sources.py --no-ocr        # 이미지 기반 슬라이드 OCR 생략(빠른 확인용)

변환 규칙 요약
  * PDF   → 글꼴 크기로 제목 단계 복원, 표는 markdown 표로, 이미지 전용 페이지는 OCR(rapidocr)
  * PPTX  → 슬라이드별 제목/본문/표/발표자 노트
  * DOCX  → 문단/제목/표
  * HTML  → markdownify
  * TXT(받아쓰기) → 5분 단위 소제목을 붙인 markdown
  * 모든 결과물은 MAX_TOKENS(o200k_base 기준) 이하가 되도록 제목 경계에서 분할
"""
from __future__ import annotations

import argparse
import datetime as dt
import glob
import html
import json
import os
import re
import shutil
import sys
import warnings
from collections import Counter
from pathlib import Path

warnings.filterwarnings("ignore")

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "machine_learning_for_health_science"
OUT = ROOT / "docs"
MANIFEST = OUT / "manifest.json"
TODAY = dt.date.today().isoformat()

MAX_TOKENS = 12000          # ChatGPT 웹에서 한 번에 읽기 편한 크기(o200k_base 토큰 기준)
HEADER_RESERVE = 400        # write_doc 이 각 파트 앞에 붙이는 머리말 몫
GITHUB_REPO = "dkdlqoddi/study-arrangement"

# 공개 범위(2026-10-24 결정): 시험대비 학습자료 요약본과 모아보기(compiled)만 docs/ 에 두어 GitHub에 올린다.
# 그 외(전체판·강의노트·슬라이드·받아쓰기·논문과제·코드·공통 자료)는 private/docs/ 에 두고 .gitignore 로 제외한다.
PUBLIC_CATEGORIES = {"study_guide_summary", "compiled"}
PRIV = ROOT / "private"
PRIV_OUT = PRIV / "docs"
RAW_BASE = f"https://raw.githubusercontent.com/{GITHUB_REPO}/main/"

# ---------------------------------------------------------------------------
# 주차 정의 (원본 폴더 구조가 불규칙해서 손으로 매핑)
#   slides  : (원본 파일명, 출력 slug, 비고)  — 같은 파일이 여러 주차에 있으면 처음 등장한 주차에서만 변환
#   reuse   : 다른 주차에서 이미 변환된 자료(링크만 표시)
#   skip    : 변환하지 않는 원본과 사유
# ---------------------------------------------------------------------------
WEEKS = [
    dict(
        n=1, folder="20260902", date="2026-09-02", slug="week01_20260902",
        title="과목 소개 · Chap1 Introduction · Chap2 Part I (Statistical Learning)",
        topics=["통계학 vs 기계학습(Two cultures)", "supervised/unsupervised/reinforcement", "f 추정, Prediction vs Inference",
                "손실함수와 최적 예측자 E[Y|X]", "Parametric vs Non-parametric", "차원의 저주", "유연성-해석력 trade-off",
                "수업 운영(중간·기말, 팀 프로젝트, AI 도구 사용 보고)"],
        exam_focus="통계학 vs 기계학습(두 문화) · prediction vs inference · 제곱오차의 최적 예측자 E[Y|X] 유도 · parametric vs non-parametric · 차원의 저주 — 서술·비교형(C급)",
        summary_pdf="1차시 시험대비 학습자료.pdf", full_pdf="1차시 시험대비 학습자료(전체판).pdf",
        notes=[("1차시 강의노트.pdf", None)],
        slides=[("Intro (2).pdf", "intro_course_overview", "과목 소개 슬라이드(이미지 위주 → OCR)"),
                ("Chap1 (1).pdf", "chap1_introduction", "ISLR Ch.1 (이미지 위주 → OCR)"),
                ("Chap2_Part1 (1).pdf", "chap2_part1_statistical_learning", "ISLR Ch.2 Part I"),
                ("Chap2_Part2 (1).pdf", "chap2_part2_assessing_model_accuracy", "ISLR Ch.2 Part II")],
        code=[],
        skip=[("Int Statistical Rev - 2021 - Efron - Prediction  Estimation  and Attribution.pdf",
               "학술지 논문 원문(저작권) — docs/common/references.md 의 DOI 링크 참고")],
    ),
    dict(
        n=2, folder="20260909", date="2026-09-09", slug="week02_20260909",
        title="Chap2 Part I 복습(f 추정, parametric/non-parametric, KNN·차원의 저주) · Chap2 Part II(MSE, Bias-Variance, Bayes classifier) · Efron 논문 발표",
        topics=["f를 왜·어떻게 추정하나", "parametric vs non-parametric", "KNN과 차원의 저주", "예측 정확도 vs 해석력", "MSE, training vs test error", "Bias-Variance trade-off", "0-1 loss, Bayes classifier, KNN 분류", "Efron(2020) Prediction·Estimation·Attribution 발표", "Shmueli(2010) To Explain or to Predict? 동료 발표"],
        exam_focus="편향–분산 분해 유도(\"연습 삼아서라도 꼭 해 보라\") · 훈련/검정 MSE와 과적합 · Bayes 분류기·Bayes 오류율 · \"문헌을 볼 때 loss function부터\"",
        summary_pdf=None, summary_md="2차시 시험대비 학습자료(요약본).md",  # 전체판에서 새로 작성한 Markdown 요약본
        full_pdf="2차시 시험대비 학습자료(전체판).pdf",
        notes=[("20260909.pdf", None)],
        slides=[("Chap03_Lec.pdf", "chap3_linear_regression", "ISLR Ch.3"),
                ("Ch04-Classification.pdf", "chap4_classification", "ISLR Ch.4 (이미지 위주 → OCR)"),
                ("To Explain or to Predict*발표자료.pdf", "student_presentation_shmueli_to_explain_or_to_predict",
                 "동료 학생의 Shmueli(2010) 논문 발표자료 — 비공개 보관(공개 범위 밖)")],
        code=[("kNN.txt", "knn_regression_demo.R", "KNN 회귀 vs 선형회귀 R 데모")],
        paper_assignment=True,
        skip=[("Int Statistical Rev - 2021 - Efron - Prediction  Estimation  and Attribution.pdf", "논문 원문(저작권)"),
              ("20260909_논문_발표자료_*.pdf", "20260909_발표PPT_v2.1.pptx 의 PDF 출력본과 동일 내용 — pptx 쪽을 변환"),
              ("논문읽기과제/20260909_발표PPT_v1.1.pptx", "발표 초안(최종본 v2.1 변환)"),
              ("논문읽기과제/20260909_발표PPT_v1.2.pptx", "발표 초안"),
              ("논문읽기과제/20260909_발표PPT_v2.1.pptx", "최종본과 다른 중간 버전"),
              ("논문읽기과제/20260909_발표PPT_v2.1 - 복사본.pptx", "중복 복사본"),
              ("논문읽기과제/발제슬라이드_Efron_2020.pptx", "발표 초안(AI 생성)"),
              ("논문읽기과제/발표슬라이드_Efron_2020_5분.pptx", "발표 초안(AI 생성)"),
              ("논문읽기과제/template.pptx", "빈 템플릿"),
              ("논문읽기과제/Efron_2020_Prediction_Estimation_Attribution_완전요약본.pdf", "같은 내용의 _source.html 을 변환"),
              ("논문읽기과제/Efron_2020_Prediction_Estimation_Attribution_요약본_3쪽.pdf", "같은 내용의 _source.html 을 변환"),
              ("논문읽기과제/Efron_예측_추정_귀속_논문_해설_요약.pdf", "같은 내용의 .docx 를 변환"),
              ("논문읽기과제/발제문_Efron_2020.pdf", "같은 내용의 _source.html 을 변환")],
    ),
    dict(
        n=3, folder="20260916", date="2026-09-16", slug="week03_20260916",
        title="Chap2 Part II 마무리 · Double descent 발표 · Chap3 Linear Regression(두 관점·likelihood·추론·변수선택·KNN 비교) · 회귀→경사하강→신경망 · Chap4 분류 시작(로지스틱, MLE·cross-entropy)",
        topics=["모델 정확도 평가 복습", "Double descent(Belkin 2019)", "선형회귀의 두 관점", "likelihood", "추론·변수선택·R²·KNN 비교", "제곱오차 → 경사하강 → 신경망(One Idea, Many Models)", "분류 문제의 정의와 risk", "선형회귀 vs 로지스틱 회귀(link)", "MLE → cross-entropy, 0-1 loss와 surrogate", "다변량 정규분포 보충 덱"],
        exam_focus="선형회귀 두 관점(true model vs projection) · 우도와 MLE = OLS, Fisher 정보 · 경사하강 → 신경망 · 0-1 손실 → cross-entropy(surrogate)",
        summary_pdf="3차시 시험대비 학습자료.pdf", full_pdf="3차시 시험대비 학습자료(전체판).pdf",
        notes=[("20260916.pdf", None)],
        slides=[("Multivariate_Gaussian_Distribution.pdf", "multivariate_gaussian_distribution", "다변량 정규분포 보충"),
                ("regression_to_neural_nets.pdf", "regression_to_neural_nets", "One Idea, Many Models: 회귀 → 신경망"),
                ("logistic_to_neural_nets.pdf", "logistic_to_neural_nets", "로지스틱 회귀 → 신경망")],
        code=[],
        reuse=[("Chap2_Part2.pdf", "week01_20260902/slides/chap2_part2_assessing_model_accuracy.md")],
        skip=[],
    ),
    dict(
        n=4, folder="20260923", date="2026-09-23", slug="week04_20260923",
        title="로지스틱 회귀 심화(우도·경사법·Newton–Raphson·odds ratio·confounding·환자-대조군) · 다항 로지스틱 · 판별분석의 출발점 · TRIPOD/PROBAST 발표",
        topics=["로지스틱 회귀 모형과 링크 함수", "0-1 손실 → 우도 → −log 우도 → 경사법", "표준오차·z·p-value, Newton–Raphson", "odds ratio, confounding", "유병률 vs 환자 비율, 코호트 vs 환자-대조군", "환자-대조군 로지스틱 회귀(선택지표 S)", "다항 로지스틱(baseline category logit)", "판별분석의 출발점(Bayes 정리)", "complete separation", "TRIPOD·PROBAST 논문 발표"],
        exam_focus="환자-대조군 로지스틱(선택지표 S 증명: 기울기 불변·절편 이동) · odds ratio·confounding · 판별분석의 출발(Bayes 정리로 뒤집기) · complete separation",
        summary_pdf="4차시 시험대비 학습자료.pdf", full_pdf="4차시 시험대비 학습자료(전체판).pdf",
        notes=[("20260923.pdf", None)],
        slides=[("Binary_Classifier_Performance.pdf", "binary_classifier_performance", "이진 분류기 성능 지표 (5~6차시 진행)")],
        code=[("NaiveBayes.txt", "naive_bayes_default.R", "e1071::naiveBayes, ISLR Default 데이터 R 예제")],
        reuse=[("Multivariate_Gaussian_Distribution.pdf", "week03_20260916/slides/multivariate_gaussian_distribution.md"),
               ("logistic_to_neural_nets.pdf", "week03_20260916/slides/logistic_to_neural_nets.md"),
               ("regression_to_neural_nets.pdf", "week03_20260916/slides/regression_to_neural_nets.md")],
        skip=[],
    ),
    dict(
        n=5, folder="20260930", date="2026-09-30", slug="week05_20260930",
        title="판별분석(LDA, p=1 → p>1) · 다변량 정규분포 · Naive Bayes·Laplace 평활 · 이진 분류기 성능(정확도 함정·임계값·민감도·특이도·ROC·AUC)",
        topics=["판별분석: p(Y|X) ⇕ p(X|Y)", "LDA p=1 판별점수·모수 추정", "p>1 다변량 정규, GEE·mixed effect 언급", "Multivariate Gaussian(밀도식, Σ, 기하)", "naive Bayes, Laplace 평활", "K=3 분류, Fisher 붓꽃", "정확도의 함정, 오류 비용, 임계값", "민감도·특이도, ROC, AUC"],
        exam_focus="LDA p=1 판별점수 유도(항 상쇄)·모수 추정(n−K) · 다변량 정규 밀도·\"외우라\"는 두 성질 · naive Bayes·Laplace 평활 · 정확도의 함정·ROC",
        summary_pdf="5차시 시험대비 학습자료.pdf", full_pdf="5차시 시험대비 학습자료(전체판).pdf",
        notes=[("20260930.pdf", None)],
        slides=[("CrossValidation.pdf", "cross_validation", "ISLR Ch.5 CV (5차시에 배포, 6~7차시에 진행 · 일부 페이지 OCR)"),
                ("bootstrap_en.pdf", "bootstrap", "Bootstrap 보충 자료 (6차시에 진행)")],
        code=[],
        reuse=[("Binary_Classifier_Performance.pdf", "week04_20260923/slides/binary_classifier_performance.md"),
               ("Multivariate_Gaussian_Distribution.pdf", "week03_20260916/slides/multivariate_gaussian_distribution.md"),
               ("logistic_to_neural_nets.pdf", "week03_20260916/slides/logistic_to_neural_nets.md"),
               ("regression_to_neural_nets.pdf", "week03_20260916/slides/regression_to_neural_nets.md"),
               ("NaiveBayes.txt", "week04_20260923/code/naive_bayes_default.R")],
        skip=[("음성 260930_183439.m4a / 음성 260930_194512.m4a / 음성 260930_204737.m4a", "Quick Share 폴더의 녹음과 동일(중복)")],
    ),
    dict(
        n=6, folder="20261007", date="2026-10-07", slug="week06_20261007",
        title="분류기 성능 심화(c-통계량=AUC 증명·discrimination vs calibration·PPV/NPV) · Naive Bayes 재정리 · Bootstrap(원리·CI·회귀·OOB) · Cross-Validation 시작(검증셋·k-fold·LOOCV)",
        topics=["ROC·AUC 복습", "c-통계량, AUC = c-통계량 증명", "discrimination vs calibration", "AUC의 한계", "민감도·특이도 vs PPV·NPV(유병률)", "학습 손실 vs 평가지표", "naive Bayes 재정리", "부트스트랩 원리·알고리즘·신뢰구간", "회귀에서의 부트스트랩, (1−1/n)ⁿ, OOB", "교차검증 대원칙, 검증셋, k-fold, LOOCV"],
        exam_focus="AUC = c-통계량 증명(구분구적법) · 판별 vs 보정, AUC 한계(증분) · PPV와 유병률 계산 · 부트스트랩 원리·백분위 구간 · (1−1/n)ⁿ → 예측오차는 CV",
        summary_pdf="6차시 시험대비 학습자료.pdf", full_pdf="6차시 시험대비 학습자료(전체판).pdf",
        notes=[("20261007.pdf", None)],
        slides=[("ModelSelection_Regularization.pdf", "model_selection_regularization", "ISLR Ch.6 (6차시 배포, 7~8차시 진행 · 이미지 위주 → OCR)"),
                ("AIC_BIC_Derivations.pdf", "aic_bic_derivations", "AIC·BIC 유도 보충 (8차시 진행)"),
                ("OtherPenaltyFunctions.pdf", "other_penalty_functions", "기타 벌점 함수 (8차시 진행 · 이미지 위주 → OCR)")],
        code=[],
        reuse=[],
        skip=[],
    ),
    dict(
        n=7, folder="20261014", date="2026-10-14", slug="week07_20261014",
        title="Cross-Validation 완결(k-fold·LOOCV 지름길·1-SE 규칙·올바른 CV) · Model Selection(subset selection·Cp/AIC/BIC/adjR²·AIC vs BIC 철학) · 축소법 시작(능형회귀·라쏘)",
        topics=["CV의 목적·검증셋 접근", "k-fold CV 식", "LOOCV 지름길 공식(hᵢ), k의 편향–분산", "CV 곡선, 분류 문제의 CV, 1-SE 규칙", "올바른 CV vs 틀린 CV(p=5000, n=50)", "모형 선택 세 방법군, AIC vs BIC 철학", "best subset·forward·backward", "Cp·AIC·BIC·adjusted R²", "자코비안과 변환한 y의 AIC", "축소의 발상, 능형회귀(λ의 CV 선택)", "라쏘(ℓ1, 변수 선택)", "PCR·PLS(교재, 미진행)"],
        exam_focus="올바른 CV vs 틀린 CV(V23 퀴즈, 정답 0.5) · LOOCV 지름길·K의 편향–분산 · AIC vs BIC 철학 · R² 금지·자코비안 함정 · 제약 ⟺ 벌점(라그랑지안)",
        summary_pdf="7차시 시험대비 학습자료.pdf", full_pdf="7차시 시험대비 학습자료(전체판).pdf",
        notes=[("20261014.pdf", None)],
        slides=[],
        code=[],
        reuse=[("CrossValidation.pdf", "week05_20260930/slides/cross_validation.md"),
               ("ModelSelection_Regularization.pdf", "week06_20261007/slides/model_selection_regularization.md")],
        skip=[("20261014-notes.pdf", "다른 과목(Topics in Biochemical Engineering, 2026-10-13) 노트가 잘못 들어온 파일 — 변환 제외")],
    ),
    dict(
        n=8, folder="20261022", date="2026-10-21", slug="week08_20261022",
        title="AIC·BIC 유도(KL 발산·Laplace 근사) · 능형회귀·라쏘 심화(해 경로·표준화·sparse·oracle·soft thresholding) · elastic net·bridge·fused lasso · LLM으로 능형·라쏘 돌릴 때 시험 주의 (Ch7 자료 배포)",
        topics=["AIC·BIC 유도: KL 발산, tr(J⁻¹I) → p, Laplace 근사 → p·log n", "제약 형태 ⟺ 벌점 형태(원과 마름모)", "능형회귀 해·해 경로·표준화", "1차원 능형 β̂ = y/(1+λ)", "라쏘: sparse vs dense, oracle property", "elastic net, 튜닝 파라미터 2개", "bridge 벌점", "soft thresholding", "grouping effect, generalized·fused lasso", "보건 응용과 LLM 시대의 메시지", "시험장 점검표(AI로 능형·라쏘)", "Chap7 Beyond Linearity 슬라이드(배포, 다음 차시)"],
        exam_focus="1차원 라쏘 soft thresholding(\"풀어보세요\") · 1차원 능형 MSE·λ* · 닫힌 해·척도 동변성·표준화 · λ는 CV(넓은 격자·U자) · sparse/dense · AIC·BIC 유도 큰 그림 · AI 점검표",
        summary_pdf="8차시 시험대비 학습자료.pdf", full_pdf="8차시 시험대비 학습자료(전체판).pdf",
        # 20261022_강의노트.pdf 는 1~8차시 누적 노트북 → 8차시(2026-10-21) 부분만 추출
        notes=[("20261022_강의노트.pdf", {"start_marker": "2026년10월21일", "label": "누적 노트북 중 8차시 부분"})],
        slides=[("Ch7_BeyondLinear.pdf", "chap7_beyond_linearity", "ISLR Ch.7 (배포됨, 8차시에는 미진행 · 이미지 위주 → OCR)"),
                ("Ch7_Supplement_Proofs.pdf", "chap7_supplement_proofs", "Ch.7 보충 증명 (배포됨, 8차시에는 미진행)")],
        code=[],
        reuse=[("AIC_BIC_Derivations.pdf", "week06_20261007/slides/aic_bic_derivations.md"),
               ("ModelSelection_Regularization.pdf", "week06_20261007/slides/model_selection_regularization.md"),
               ("OtherPenaltyFunctions.pdf", "week06_20261007/slides/other_penalty_functions.md")],
        skip=[("20261022_강의노트.pdf (p.1~235)", "1~7차시 누적 부분은 각 주차의 강의노트와 동일하여 8차시 부분(p.236~)만 변환")],
    ),
    # ---- 2026-10-28 중간고사 이후(기말 범위). 2026-12-12 ML_기말고사/ 폴더로 받은 자료 ----
    #   9차시: 전체판 PDF만 받음 → 전체판(비공개)에서 요약본 Markdown을 작성(2026-12-12, P11) → summary_md 로 공개
    #   10~13차시: 자습용 HTML 학습자료 → summary_html (본문 공개, 녹음 전사는 비공개로 분리)
    #   compiled_keywords: HTML 학습자료는 절 이름이 차시마다 달라서 모아보기(COMPILED)별로 찾을 제목을 따로 지정
    #   exam_label: 주차 README '시험 포인트' 제목(기말 범위 차시)
    dict(
        n=9, folder="20261104", date="2026-11-04", slug="week09_20261104",
        title="6.3 차원축소(PCA·PCR·PLS)와 6장 정리 · Ch7 Moving Beyond Linearity 도입(다항회귀 → 구간 다항식 → 스플라인 → 평활 스플라인) · 기말 형식(면담) 고심 발언",
        topics=["PCA(분산 최대화 = 공분산행렬의 고유벡터)·PCR·PLS(Cor²·Var)", "6장 정리(CV, 희소 → 라쏘·조밀 → 릿지, 라쏘 vs 오라클)",
                "Ch7 도입: 기온–사망률, 다항회귀 → 스플라인 → 평활 스플라인·GAM", "기말 형식(면담) 고심, 목적함수가 알고리즘보다 중요"],
        exam_focus="PCA 문제 max Var(αᵀX) s.t. αᵀα = 1 → 공분산행렬의 첫 고유벡터·최댓값 = 첫 고유값(\"손으로 풀 수 있어요\") · PCR이 Y를 보지 않는 본질적 문제(\"허황된 꿈\", 꼬랑지 성분) vs PLS의 Cor²·Var · 표준화(\"패키지 10%는 안 해 줌\") · \"목적함수를 이해하는 게 100배, 1000배 중요\" · 다항회귀 → 스플라인 → 평활 스플라인의 흐름 · 면담형 2~3분 설명(요약본 §6.4)",
        exam_label="2026-12-16 기말고사 대비 — 형식은 ETL 공지 확인",
        summary_pdf=None, summary_md="9차시 시험대비 학습자료(요약본).md",  # 전체판에서 새로 작성한 Markdown 요약본(P11)
        full_pdf="9차시 시험대비 학습자료(전체판).pdf",
        notes=[], slides=[], code=[], reuse=[],
        skip=[("강의노트·녹음·칠판 사진·슬라이드", "이번에 받은 자료는 전체판 PDF뿐(전체판이 강의노트 65쪽·녹음 56.1분·칠판 17장·슬라이드 71장을 이미 반영). 슬라이드는 6·8차시에서 변환됨")],
    ),
    dict(
        n=10, folder="20261111", date="2026-11-11", slug="week10_20261111",
        title="Ch7 Moving Beyond Linearity(다항·계단·스플라인·평활 스플라인·국소회귀·GAM) · BKMR · DLM/DLNM · GAM 실습(mgcv) · Ch8 트리 기반 방법(트리·가지치기·배깅·RF·부스팅)",
        topics=["기저함수 확장: 다항회귀(전역)·계단함수", "구간 다항식·3차 스플라인(K+4)·절단 거듭제곱 기저·자연 스플라인", "R bs()·ns(), knot 배치와 자유도",
                "평활 스플라인: 벌점 λ∫g''², 유효자유도 tr(S_λ), LOOCV 지름길", "국소회귀(loess)", "GAM: 가법 구조·backfitting·로지스틱 GAM",
                "BKMR: 혼합 노출, 가우시안 커널, KMR = 혼합모형, spike-and-slab·계층적 변수선택(PIP)", "DLM/DLNM: 지연효과, cross-basis, 노출-지연-반응 곡면",
                "mgcv: s()·te(), k 점검(gam.check), 포아송·음이항, AIC 선택", "트리: 재귀적 이진 분할, 비용-복잡도 가지치기, Gini·교차엔트로피",
                "배깅·OOB·랜덤포레스트·부스팅·변수 중요도", "정형(tabular) 데이터에서 트리 앙상블 vs 딥러닝(TabPFN)"],
        exam_focus="다섯 비선형 도구의 공통점(기저함수 확장 + 최소제곱/GLM)과 전역 vs 국소 · 3차 스플라인 모수 K+4, 자연 스플라인은 경계 선형 제약 · 평활 스플라인 λ = 0 보간 / λ → ∞ 직선, 유효자유도 = tr(S_λ) · GAM의 가법 구조와 해석 · BKMR·DLNM은 환경보건 응용(혼합 노출·지연효과) · 트리: RSS 최소 박스·탐욕적 분할·α|T| 가지치기 → 배깅·RF·부스팅 (Claude 정리 '시험 포인트' 기준)",
        exam_label="2026-12-16 기말고사 대비 — 형식은 ETL 공지 확인",
        summary_html="index.html",
        compiled_keywords={"overviews.md": ["수업 진행", "한눈에 보기"], "summary_tables.md": ["핵심 공식 모음"],
                           "glossary.md": ["용어집"], "exam_questions.md": ["종합 예상 문제"]},
    ),
    dict(
        n=11, folder="20261118", date="2026-11-18", slug="week11_20261118",
        title="Ch8 트리 기반 방법(회귀·분류 트리, 가지치기, 배깅·OOB, 랜덤포레스트, 부스팅, 변수 중요도·XAI) · Ch9 SVM 1부(초평면, maximal margin, support vector classifier, feature expansion)",
        topics=["목적함수(loss + penalty) vs 알고리즘 구분", "회귀 트리: RSS 최소화 박스, recursive binary splitting(top-down·greedy)", "cost complexity pruning RSS + α|T|, α는 CV",
                "분류 트리: 오류율·Gini·cross-entropy", "트리 vs 선형 모형, 장단점", "배깅: 평균은 분산을 줄인다, OOB 오차",
                "랜덤포레스트: m ≈ √p로 트리 간 상관↓, Var = ρσ² + (1−ρ)σ²/B", "부스팅: 작은 트리·shrinkage λ·B·d", "변수 중요도·SHAP(예측 기여 ≠ 인과)",
                "hyperplane, maximal margin classifier", "support vector classifier: slack·budget C", "feature expansion → kernel(예습), primal → dual 보충"],
        exam_focus="새 방법은 objective function(loss + penalty)과 algorithm을 구분 · 분할은 RSS를 항상 줄인다 → 감소폭 기준, greedy라 결과는 무조건 과적합 → 가지치기(α는 CV) · 이진 Gini 2p(1−p) · 배깅 평균의 분산 ρσ² + (1−ρ)σ²/B → RF의 탈상관 · 부스팅은 B가 크면 과적합 · 변수 중요도는 인과가 아님 · ISLR의 C(budget)와 소프트웨어 cost는 반대 방향",
        exam_label="2026-12-16 기말고사 대비 — 형식은 ETL 공지 확인",
        summary_html="ML4HS_20261118_study_guide.html",
        compiled_keywords={"overviews.md": ["오늘 강의 큰 그림"], "summary_tables.md": ["핵심 공식 한 장 정리", "한눈에 비교", "튜닝 파라미터와 R 함수"],
                           "key_points.md": ["헷갈리기 쉬운 포인트"], "exam_questions.md": ["3.5 셀프 테스트"]},
    ),
    dict(
        n=12, folder="20261125", date="2026-11-25", slug="week12_20261125",
        title="SVM 2부(primal → dual, 내적만 필요한 이유, KKT, 커널 트릭, 다중클래스, hinge loss + ridge) · Ch10 딥러닝(신경망·CNN·RNN·SGD·double descent) · Dropout·입력 잡음 = ridge 증명",
        topics=["MMC의 primal → Lagrangian → dual, 강쌍대성", "w = Σαᵢyᵢxᵢ, 해가 내적(Gram 행렬)에만 의존", "KKT 상보성: support vector만 αᵢ > 0",
                "커널 트릭: 다항 커널(p=2, d=2 → 6차원), radial 커널(무한 차원, γ)", "ROC·다중클래스(OVA vs OVO)", "SVC = hinge loss + ridge penalty, 로지스틱과 비교",
                "단층·다층 신경망, 활성함수(sigmoid → ReLU), MNIST 모수 수", "CNN(합성곱·풀링), 문서 분류(bag-of-words), RNN, 시계열(NYSE)",
                "경사하강·역전파·SGD, early stopping", "Dropout = 데이터 가중 ridge, 입력 잡음 = ridge (증명)", "Double descent, 최소 노름 해"],
        exam_focus="Lagrange multiplier(\"평생 써먹을 테크닉\") → w = Σαᵢyᵢxᵢ, 해가 내적에만 의존 → 커널 트릭 · KKT: support vector만 αᵢ > 0 · p = 2, d = 2 다항 커널 = 6차원 φ의 내적 · SVM = hinge loss + ridge penalty · 딥러닝 = 설명변수를 스스로 만드는 회귀, 모수 ≫ 표본 → regularization · dropout·입력 잡음의 기댓값 = ridge penalty(증명) · \"Regularization이 현 시점에서 가장 중요한 키워드\"",
        exam_label="2026-12-16 기말고사 대비 — 형식은 ETL 공지 확인",
        summary_html="20261125_학습자료.html",
        # 원본 학습자료의 명백한 오기를 공개 변환본에서 고친다(원문은 그대로, [정정] 표시). (원문, 고친 글) — 원문이 정확히 한 번 나와야 한다
        errata=[("SVC의 budget C가 큼 (C와 λ는 반대 방향).",
                 "SVC의 budget C가 큼 (C와 λ는 같은 방향 — λ와 반대인 것은 소프트웨어 cost = 1/(2λ)). "
                 "[정정: 원문은 '(C와 λ는 반대 방향)'으로 적혀 있으나 바로 앞 문장과 모순되는 오기 — 저장소 변환본에서 고침]")],
        compiled_keywords={"overviews.md": ["오늘 수업의 큰 그림"], "summary_tables.md": ["한 장 요약 노트"], "key_points.md": ["교수님이 강조한 것"],
                           "exam_questions.md": ["서술형 예상문제", "계산 문제", "객관식 퀴즈"], "glossary.md": ["플래시카드"]},
    ),
    dict(
        n=13, folder="20261202", date="2026-12-02", slug="week13_20261202",
        title="Ch10 딥러닝 정리(신경망·CNN·RNN·역전파·정규화 요령·double descent) · Ch11 생존분석(중도절단, S(t)·h(t), Kaplan–Meier, log-rank, Cox PH, partial likelihood, C-index) · Ch13 다중검정(FWER·Bonferroni·Holm·FDR·BH·permutation)",
        topics=["신경망 = 선형결합 → 비선형 활성화, softmax·cross-entropy", "CNN·RNN·단어 임베딩, RNN vs AR", "경사하강·역전파, 정규화 요령(dropout·증강·early stopping)",
                "언제 딥러닝을 쓰나(tabular·낮은 SNR), double descent", "중도절단(censoring) 종류, (Y, δ), 독립 중도절단 가정", "생존함수 S(t)·위험함수 h(t)",
                "Kaplan–Meier 추정량(risk set), log-rank 검정(Mantel–Haenszel)", "LRT·Wald·Score 검정(log-rank = Cox의 score test)",
                "Cox 비례위험 모형(semi-parametric), HR = e^β, partial likelihood", "Cox 정규화(축소), C-index, immortal time bias",
                "다중검정: FWER, Bonferroni, Holm", "FDR, Benjamini–Hochberg, permutation p-value, 재현성(RDR)"],
        exam_focus="hazard는 확률이 아니라 순간 사망률, HR = e^β(PH 가정) · censoring은 버리지 않는다 (Y, δ) · KM(risk set의 곱)·log-rank(= Cox의 score test) 손계산 · Cox = semi-parametric, partial likelihood = 생존분석의 loss → 정규화·C-index · HR은 인과 측도가 아님, immortal time bias · 딥러닝 = 비선형 g로 설명변수를 만드는 모형, 정규화는 하나의 원리(ridge) · FWER(Bonferroni·Holm) vs FDR(BH) · p-value는 귀무분포에서(부트스트랩 꼬리 ✗ → permutation)",
        exam_label="2026-12-16 기말고사 대비 — 형식은 ETL 공지 확인",
        summary_html="20261202_study_guide.html",
        compiled_keywords={"overviews.md": ["한눈에 보는 세 챕터", "강의 타임라인"], "summary_tables.md": ["공식 요약"],
                           "key_points.md": ["교수님이 특히 강조한 것", "교수님 말투로 보는 우선순위", "교수님이 수업 중 던진 질문"],
                           "exam_questions.md": ["계산 연습문제", "개념 퀴즈"], "glossary.md": ["플래시카드"]},
    ),
]

# 2차시 논문읽기과제 폴더
PAPER_ASSIGNMENT = [
    # (원본 상대경로, 출력 파일명, 제목, 변환 방식)
    ("20260909_발표PPT_v2.1.pptx", "efron_presentation_final.md", "Efron(2020) 논문 발표 슬라이드(최종본, 발표자 노트 포함)", "pptx"),
    ("논문읽기과제/발제문_Efron_2020_source.html", "efron_presentation_brief.md", "Efron(2020) 발제문(1쪽)", "html"),
    ("논문읽기과제/Efron_2020_Prediction_Estimation_Attribution_요약본_3쪽_source.html", "efron_summary_3pages.md", "Efron(2020) 요약본(3쪽)", "html"),
    ("논문읽기과제/Efron_2020_Prediction_Estimation_Attribution_완전요약본_source.html", "efron_summary_full.md", "Efron(2020) 완전요약본(28쪽)", "html"),
    ("논문읽기과제/Efron_Prediction_Estimation_Attribution_한국어_요약.pdf", "efron_summary_korean_short.md", "Efron(2020) 한국어 요약(4쪽)", "pdf-doc"),
    ("논문읽기과제/Efron_예측_추정_귀속_논문_해설_요약.docx", "efron_guide_beginner.md", "Efron(2020) 입문자용 해설 요약(14쪽, 표 15개)", "docx"),
]

# ---------------------------------------------------------------------------
# 공통 유틸
# ---------------------------------------------------------------------------
_enc = None


def tokens(text: str) -> int:
    global _enc
    if _enc is None:
        import tiktoken
        _enc = tiktoken.get_encoding("o200k_base")
    return len(_enc.encode(text, disallowed_special=()))



def rel(path: Path) -> str:
    return str(path.relative_to(ROOT)).replace(os.sep, "/")


# ---------------------------------------------------------------------------
# PDF → Markdown (구현은 tools/pdfmd.py)
# ---------------------------------------------------------------------------
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pdfmd import pdf_to_md, join_lines as join_wrapped, joiner, clean_text, md_escape_cell, BULLET_RE, HANGUL  # noqa: E402
from htmlmd import html_guide_to_md  # noqa: E402  (10차시~ HTML 학습자료)


# ---------------------------------------------------------------------------
# PPTX / DOCX / HTML / 받아쓰기
# ---------------------------------------------------------------------------
def pptx_to_md(path: Path) -> tuple[str, dict]:
    from pptx import Presentation
    from pptx.util import Emu  # noqa: F401

    prs = Presentation(path)
    out = []
    for n, slide in enumerate(prs.slides, 1):
        title = ""
        if slide.shapes.title is not None and slide.shapes.title.has_text_frame:
            title = clean_text(slide.shapes.title.text_frame.text.replace("\n", " "))
        if not title:
            for sh in slide.shapes:
                if sh.has_text_frame and sh.text_frame.text.strip():
                    title = clean_text(sh.text_frame.text.replace("\n", " "))[:80]
                    break
        out.append(f"\n## 슬라이드 {n}" + (f": {title}" if title else "") + "\n")
        shapes = sorted(slide.shapes, key=lambda s: ((s.top or 0), (s.left or 0)))
        for sh in shapes:
            if sh.has_text_frame:
                paras = []
                for p in sh.text_frame.paragraphs:
                    t = clean_text("".join(r.text for r in p.runs) or p.text)
                    if not t:
                        continue
                    if t == title and sh == slide.shapes.title:
                        continue
                    lvl = p.level or 0
                    paras.append(("  " * lvl + "- " + t) if (lvl > 0 or len(sh.text_frame.paragraphs) > 1) else t)
                if paras:
                    out.append("\n".join(paras) + "\n")
            if getattr(sh, "has_table", False) and sh.has_table:
                rows = []
                for r_i, row in enumerate(sh.table.rows):
                    cells = [md_escape_cell(clean_text(c.text)) for c in row.cells]
                    rows.append("| " + " | ".join(cells) + " |")
                    if r_i == 0:
                        rows.append("|" + "---|" * len(cells))
                out.append("\n".join(rows) + "\n")
            if sh.shape_type == 13:
                out.append("_[그림]_\n")
        if slide.has_notes_slide:
            nt = clean_text(slide.notes_slide.notes_text_frame.text)
            if nt:
                notes_lines = [ln.strip() for ln in slide.notes_slide.notes_text_frame.text.splitlines() if ln.strip()]
                out.append("> **발표자 노트:** " + "\n> ".join(notes_lines) + "\n")
    md = re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip() + "\n"
    return md, {"slides": len(prs.slides), "method": "pptx"}


def docx_to_md(path: Path) -> tuple[str, dict]:
    import docx
    from docx.table import Table
    from docx.text.paragraph import Paragraph

    d = docx.Document(path)
    out = []
    ntab = 0
    for child in d.element.body.iterchildren():
        tag = child.tag.split("}")[-1]
        if tag == "p":
            p = Paragraph(child, d)
            t = clean_text(p.text)
            if not t:
                continue
            style = (p.style.name or "") if p.style is not None else ""
            m = re.match(r"Heading (\d)", style)
            if style == "Title":
                out.append("## " + t)
            elif m:
                out.append("#" * min(int(m.group(1)) + 1, 6) + " " + t)
            elif "List" in style or child.find(".//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}numPr") is not None:
                out.append("- " + t)
            else:
                bold = all(r.bold for r in p.runs if r.text.strip()) and len(t) <= 80 and p.runs
                out.append(("**" + t + "**") if bold else t)
        elif tag == "tbl":
            tb = Table(child, d)
            ntab += 1
            rows = []
            for r_i, row in enumerate(tb.rows):
                cells = [md_escape_cell(clean_text(c.text)) for c in row.cells]
                rows.append("| " + " | ".join(cells) + " |")
                if r_i == 0:
                    rows.append("|" + "---|" * len(cells))
            out.append("\n".join(rows))
    md = "\n\n".join(out).strip() + "\n"
    return md, {"tables": ntab, "method": "docx"}


def html_to_md(path: Path) -> tuple[str, dict]:
    from bs4 import BeautifulSoup
    from markdownify import markdownify

    raw = path.read_text(encoding="utf-8", errors="replace")
    soup = BeautifulSoup(raw, "html.parser")
    for t in soup(["style", "script", "img", "svg"]):
        t.decompose()
    md = markdownify(str(soup.body or soup), heading_style="ATX", bullets="-")
    md = html.unescape(md)
    md = re.sub(r"[ \t]+\n", "\n", md)
    md = re.sub(r"\n{3,}", "\n\n", md).strip() + "\n"
    # 문서 제목(h1)은 우리 헤더에서 쓰므로 한 단계 내림
    md = re.sub(r"^# ", "## ", md, flags=re.M)
    return md, {"method": "html"}


TS_RE = re.compile(r"^\[(\d{1,3}):(\d{2})\]\s*(.*)$")


def transcript_to_md(path: Path) -> tuple[str, dict]:
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    out = []
    cur_block = -1
    last_ts = 0
    n = 0
    for ln in lines:
        m = TS_RE.match(ln.strip())
        if not m:
            if ln.strip():
                out.append(ln.strip())
            continue
        mm, ss, txt = int(m.group(1)), int(m.group(2)), clean_text(m.group(3))
        sec = mm * 60 + ss
        last_ts = max(last_ts, sec)
        block = sec // 300
        if block != cur_block:
            cur_block = block
            out.append(f"\n## {block*5:02d}:00 – {block*5+5:02d}:00\n")
        if txt:
            out.append(f"[{mm:02d}:{ss:02d}] {txt}  ")
            n += 1
    md = "\n".join(out).strip() + "\n"
    return md, {"lines": n, "duration": f"{last_ts//60}분 {last_ts%60}초", "method": "txt"}


# ---------------------------------------------------------------------------
# 분할 + 저장
# ---------------------------------------------------------------------------
_HEAD_RE = re.compile(r"^(#{2,6}) ")


def _orphan_heading(seg: str, nxt: str) -> bool:
    """seg 가 '제목 + 200자 미만 도입문'으로 끝나고 nxt 가 그보다 깊은 제목(하위 절)으로 시작하면 True.
    본문이 아예 없는 제목으로 끝나면 다음 제목의 단계와 상관없이 True(HTML 원본은 부록 제목과 하위 제목이 같은 단계이기도 하다)."""
    lines = seg.splitlines()
    heads = [(i, len(m.group(1))) for i, ln in enumerate(lines) if (m := _HEAD_RE.match(ln))]
    if not heads:
        return False
    i, lvl = heads[-1]
    body = "".join(ln.strip() for ln in lines[i + 1:])
    first = next((ln for ln in nxt.splitlines() if ln.strip()), "")
    m = _HEAD_RE.match(first)
    return m is not None and (not body or (len(body) < 200 and len(m.group(1)) > lvl))


def split_md(md: str, max_tokens: int) -> list[str]:
    if tokens(md) <= max_tokens:
        return [md]
    # 제목 경계로 세그먼트화 (## 우선, 부족하면 ###, ####). 그 단계보다 상위 제목도 경계로 삼는다 —
    # 아니면 "### 6. 큰 절" 제목이 앞 소절 끝에 붙어, 하위 절은 다음 파트로 가고 앞 파트 끝에 제목만 남는다.
    for level in ("## ", "### ", "#### "):
        bound = re.compile(r"^#{2,%d} " % (len(level) - 1))
        segs: list[str] = []
        cur: list[str] = []
        in_code = False
        for ln in md.splitlines(keepends=True):
            if ln.lstrip().startswith("```"):
                in_code = not in_code
            if not in_code and bound.match(ln) and cur:
                segs.append("".join(cur))
                cur = []
            cur.append(ln)
        if cur:
            segs.append("".join(cur))
        if len(segs) > 1 and max(tokens(s) for s in segs) <= max_tokens:
            break
    # 여전히 큰 세그먼트는 빈 줄(문단) 경계로 쪼갬
    fine: list[str] = []
    for s in segs:
        if tokens(s) <= max_tokens:
            fine.append(s)
            continue
        paras = re.split(r"(\n\s*\n)", s)
        chunk = ""
        for p in paras:
            if tokens(chunk + p) > max_tokens and chunk.strip():
                fine.append(chunk)
                chunk = ""
            chunk += p
        if chunk.strip():
            fine.append(chunk)
    # 제목과 짧은 도입문뿐이고 바로 다음 세그먼트가 그 하위 절이면 둘을 붙인다(파트 끝에 제목만 남지 않게)
    glued: list[str] = []
    for s in fine:
        if glued and _orphan_heading(glued[-1], s) and tokens(glued[-1] + s) <= max_tokens:
            glued[-1] += s
        else:
            glued.append(s)
    # 세그먼트를 max_tokens 이하로 묶기
    parts: list[str] = []
    cur_txt = ""
    for s in glued:
        if cur_txt and tokens(cur_txt + s) > max_tokens:
            parts.append(cur_txt)
            cur_txt = ""
        cur_txt += s
    if cur_txt.strip():
        parts.append(cur_txt)
    return [p.strip() + "\n" for p in parts if p.strip()]


EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
# 하이픈/점으로 구분된 한국 전화번호 형식만(OCR로 읽힌 표의 숫자열을 잘못 지우지 않도록 구분자 필수)
PHONE_RE = re.compile(r"(?<!\d)0\d{1,2}[-.]\d{3,4}[-.]\d{4}(?!\d)")


# 실명 치환 목록은 공개 소스에 두지 않고 private/redact.json 에서 읽는다.
#   형식: [["치환할 이름", "[발표자]"], ...]  (private/ 는 .gitignore 로 제외)
def _load_redact() -> list[tuple[str, str]]:
    f = PRIV / "redact.json"
    if f.exists():
        try:
            return [tuple(x) for x in json.loads(f.read_text(encoding="utf-8"))]
        except Exception as e:
            print("경고: private/redact.json 을 읽을 수 없음:", e)
    return []


REDACT = _load_redact()


def scrub_pii(text: str) -> str:
    """공개 저장소에 올라가면 안 되는 이메일·전화번호·동료 실명 제거(OCR/받아쓰기에 섞여 들어오는 경우 대비)."""
    text = EMAIL_RE.sub("[이메일 제거]", text)
    text = PHONE_RE.sub("[전화번호 제거]", text)
    for src, dst in REDACT:
        # 띄어쓰기 복원 과정에서 이름이 '홍 길 동'처럼 갈라질 수 있으므로 음절 사이 공백을 허용해 치환
        text = re.sub(r"\s*".join(map(re.escape, src)), dst, text)
    return text


def apply_errata(body: str, errata: list[tuple[str, str]], week: int) -> str:
    """WEEKS[n]["errata"] 의 (원문, 고친 글)을 공개 본문에 적용. 원문이 정확히 한 번 나오지 않으면 변환을 멈춘다
    (원본이 바뀌어 정정이 조용히 빠지거나 엉뚱한 곳에 들어가지 않게)."""
    for old, new in errata:
        n = body.count(old)
        if n != 1:
            sys.exit(f"오류: {week}차시 정오표 원문이 {n}번 나옴(1번이어야 함): {old[:40]}")
        body = body.replace(old, new)
    return body


def write_doc(md: str, out_path: Path, title: str, source_rel: str, method: str, week_readme: str,
              note: str = "", max_tokens: int = MAX_TOKENS, extra_meta: str = "", raw_nav: bool = False) -> list[dict]:
    """md 를 분할하여 out_path(또는 out_path 의 _partNN 변형)로 저장하고 파일 목록(+토큰 수) 반환.
    raw_nav=True(공개 모아보기): 머리말에 이전·다음 파트와 허브의 전체 raw URL 한 줄을 더한다 — raw 텍스트로 읽는 ChatGPT는
    상대 링크를 따라가지 못하므로(시험 중에는 사람이 URL을 대신 칠 수도 없다)."""
    md = scrub_pii(md)
    parts = split_md(md, max_tokens - HEADER_RESERVE)  # 파트 머리말(제목·출처·링크) 토큰 여유
    total = len(parts)
    paths = []
    for k in range(total):
        if total == 1:
            paths.append(out_path)
        else:
            paths.append(out_path.with_name(f"{out_path.stem}_part{k+1:02d}{out_path.suffix}"))
    files = []
    for k, (p, body) in enumerate(zip(paths, parts)):
        p.parent.mkdir(parents=True, exist_ok=True)
        nav = []
        if total > 1:
            if k > 0:
                nav.append(f"[◀ 이전 부분]({paths[k-1].name})")
            if k < total - 1:
                nav.append(f"[다음 부분 ▶]({paths[k+1].name})")
        depth = len(p.relative_to(OUT).parts) - 1
        up = "../" * depth
        nav.append(f"[주차 인덱스]({os.path.relpath((OUT / week_readme), p.parent).replace(os.sep, '/')})")
        nav.append(f"[전체 인덱스]({up}../INDEX.md)")
        head = [
            "<!-- 자동 생성 파일: tools/convert_sources.py 가 원본에서 변환. 직접 수정하지 말고 원본/스크립트를 고치세요. -->",
            f"# {title}" + (f" ({k+1}/{total})" if total > 1 else ""),
            "",
            f"> 원본: `{source_rel}` · 변환 방식: {method} · 생성일: {TODAY}" + (f" · {extra_meta}" if extra_meta else ""),
        ]
        if note:
            head.append(f"> ⚠️ {note}")
        head.append("> " + " · ".join(nav))
        if raw_nav:
            rn = ([f"이전 {RAW_BASE}{rel(paths[k-1])}"] if total > 1 and k > 0 else []) \
                + ([f"다음 {RAW_BASE}{rel(paths[k+1])}"] if total > 1 and k < total - 1 else []) + [f"허브 {RAW_BASE}llms.txt"]
            head.append("> AI용 전체 URL — " + " · ".join(rn))
        head.append("")
        head.append("---")
        head.append("")
        text = scrub_pii("\n".join(head) + body)  # 머리말의 원본 파일명에 든 실명도 치환
        p.write_text(text, encoding="utf-8")
        files.append({"path": rel(p), "tokens": tokens(text), "chars": len(text)})
    return files


# ---------------------------------------------------------------------------
# 주차 처리
# ---------------------------------------------------------------------------
def rec_id(txt_name: str) -> str:
    m = re.match(r"\d{8}-(\w+) 받아쓰기", txt_name)
    key = m.group(1) if m else "x"
    return f"rec{key}" if key.isdigit() else f"rec_{key}"


def process_week(w: dict, use_ocr: bool, max_tokens: int) -> dict:
    folder = SRC / w["folder"]
    wdir = OUT / w["slug"]
    for d in (wdir, PRIV_OUT / w["slug"]):
        if d.exists():
            shutil.rmtree(d)
    wdir.mkdir(parents=True)
    week_readme = f"{w['slug']}/README.md"
    entries: list[dict] = []
    log = lambda *a: print(f"[{w['slug']}]", *a, flush=True)

    def add(category, title, files, source, method, note="", stats=None):
        entries.append(dict(category=category, title=title, files=files, source=source, method=method,
                            note=note, stats=stats or {}))

    # 시험대비 학습자료(요약본)
    if w.get("summary_pdf"):
        src = folder / w["summary_pdf"]
        log("요약본", src.name)
        md, st = pdf_to_md(src, "doc", use_ocr=use_ocr)
        files = write_doc(md, wdir / "study_guide_summary.md", f"{w['n']}차시 시험대비 학습자료 (요약본)", rel(src),
                          st["method"], week_readme, max_tokens=max_tokens,
                          extra_meta=f"원본 {st['pages']}쪽")
        add("study_guide_summary", f"{w['n']}차시 시험대비 학습자료 (요약본)", files, rel(src), st["method"], stats=st)

    # 시험대비 학습자료(요약본) — Markdown 원본(전체판에서 직접 작성한 경우)
    if w.get("summary_md"):
        src = folder / w["summary_md"]
        if not src.exists():
            log("경고: Markdown 요약본 없음", src.name)
        else:
            log("요약본(md)", src.name)
            body = src.read_text(encoding="utf-8").strip() + "\n"
            # 제목 단계를 한 단계 내려 PDF 변환 결과(문서 제목 ##, 절 ###, 소절 ####)와 맞춤
            body = re.sub(r"^(#{1,5})\s", lambda m: "#" * (len(m.group(1)) + 1) + " ", body, flags=re.M)
            body = apply_errata(body, w.get("errata", []), w["n"])
            files = write_doc(body, wdir / "study_guide_summary.md", f"{w['n']}차시 시험대비 학습자료 (요약본)", rel(src),
                              "markdown", week_readme, max_tokens=max_tokens, extra_meta="Markdown 원본(전체판 기반 작성)")
            add("study_guide_summary", f"{w['n']}차시 시험대비 학습자료 (요약본)", files, rel(src), "markdown",
                stats={"method": "markdown", "pages": 0})

    # 학습자료(HTML) — 10차시부터 자습용 HTML로 만든 학습자료. 본문은 요약본 자리(공개),
    # 본문에 실린 녹음 전사(부록·슬라이드별 녹음 클립)는 받아쓰기와 같은 비공개 자료로 분리한다.
    if w.get("summary_html"):
        src = folder / w["summary_html"]
        log("학습자료(html)", src.name)
        body, tr, st = html_guide_to_md(src)
        body = apply_errata(body, w.get("errata", []), w["n"])
        if not st["transcript_blocks"] and re.search(r"class=\"[^\"]*(?:transcript|blk-rec|recclip)|id=\"transcript|<(?:h[1-6]|summary)[^>]*>[^<]*(?:전사|녹취)",
                                                     src.read_text(encoding="utf-8", errors="replace"), re.I):
            log("경고: 원본에 녹음 전사로 보이는 부분이 있는데 분리한 블록이 0개 — 공개 본문에 전사가 남았는지 확인", src.name)
        nmath = st["katex_annot"] + st["katex_rebuilt"] + st["mathjax"]
        note = ("HTML 자습 자료를 Markdown으로 옮긴 것입니다. 슬라이드·칠판·필기 이미지는 빠졌고 그림 설명만 남겼습니다. "
                + ("녹음 전사 원문은 비공개로 분리했습니다. " if st["transcript_blocks"] else "")
                + "'Claude 해설·정리·출제'와 '(Claude 보충)'은 AI가 쓴 설명입니다(교수님 말씀 아님)."
                + (" 수식은 HTML 렌더링에서 TeX로 복원한 근사입니다." if st["katex_rebuilt"] else ""))
        title = f"{w['n']}차시 학습자료 (HTML 학습자료 변환본)"
        files = write_doc(body, wdir / "study_guide_summary.md", title, rel(src), "html-guide", week_readme,
                          note=note, max_tokens=max_tokens,
                          extra_meta=" · ".join(x for x in (f"수식 {nmath}개" if nmath else "", f"객관식 {st['mcq']}문항" if st["mcq"] else "",
                                                             f"플래시카드 {st['flashcards']}장" if st["flashcards"] else "") if x))
        add("study_guide_summary", title, files, rel(src), "html-guide", stats=st)
        if tr.strip():
            files = write_doc(tr, wdir / "transcripts" / "guide_transcripts.md", f"{w['n']}차시 녹음 전사 (HTML 학습자료에서 분리)",
                              rel(src), "html-guide", week_readme,
                              note="Whisper 자동 전사라 오인식이 많습니다. 학습자료 본문의 녹음 인용·요약과 대조하세요.",
                              max_tokens=max_tokens, extra_meta=f"전사 블록 {st['transcript_blocks']}개")
            add("transcripts", f"녹음 전사 (HTML 학습자료 부록·녹음 클립 {st['transcript_blocks']}개)", files, rel(src), "html-guide",
                stats={"method": "html-guide"})

    # 시험대비 학습자료(전체판)
    if w.get("full_pdf"):
        src = folder / w["full_pdf"]
        log("전체판", src.name)
        md, st = pdf_to_md(src, "doc", use_ocr=use_ocr)
        files = write_doc(md, wdir / "study_guide_full" / "study_guide_full.md",
                          f"{w['n']}차시 시험대비 학습자료 (전체판)", rel(src), st["method"], week_readme,
                          note="전체판의 슬라이드 이미지는 텍스트로 옮기지 못했습니다. 이미지 위치는 _[그림/슬라이드 이미지]_ 로 표시했고, 슬라이드 내용은 '슬라이드 원문' 박스와 slides/ 폴더를 참고하세요.",
                          max_tokens=max_tokens, extra_meta=f"원본 {st['pages']}쪽")
        add("study_guide_full", f"{w['n']}차시 시험대비 학습자료 (전체판)", files, rel(src), st["method"], stats=st)

    # 강의노트
    for name, opt in w.get("notes", []):
        src = folder / name
        import pymupdf
        pages = None
        extra = ""
        if opt and opt.get("start_marker"):
            d = pymupdf.open(src)
            start = next((i for i in range(len(d)) if opt["start_marker"] in d[i].get_text()), None)
            if start is None:
                log("경고: start_marker 를 찾지 못함", name)
                start = 0
            pages = list(range(start, len(d)))
            extra = f"{opt.get('label','')} (원본 p.{start+1}~{len(d)})"
        log("강의노트", name, extra)
        md, st = pdf_to_md(src, "notes", pages=pages, use_ocr=use_ocr)
        files = write_doc(md, wdir / "lecture_notes.md", f"{w['n']}차시 강의노트 (OneNote 내보내기)", rel(src), st["method"],
                          week_readme,
                          note="OneNote 필기 PDF에서 텍스트 층을 추출했고, 슬라이드 캡처만 있는 페이지는 OCR로 읽었습니다. 손글씨·수식은 누락될 수 있습니다. 교수님 말씀 원문은 전체판의 '부록 A 강의노트 원문'이 더 정확합니다.",
                          max_tokens=max_tokens, extra_meta=(extra or f"원본 {st['pages']}쪽") + f" · OCR {st['ocr_pages']}쪽")
        add("lecture_notes", f"{w['n']}차시 강의노트", files, rel(src), st["method"], note=extra, stats=st)

    # 슬라이드
    for name, slug, desc in w.get("slides", []):
        src = folder / name
        if "*" in name:  # 파일명에 실명이 든 원본은 글롭 패턴으로 지정
            matches = sorted(folder.glob(name))
            if not matches:
                log("경고: 원본 없음", name)
                continue
            src = matches[0]
        log("슬라이드", src.name)
        label = desc if "*" in name else f"{Path(name).stem} — {desc}"
        md, st = pdf_to_md(src, "slides", use_ocr=use_ocr)
        files = write_doc(md, wdir / "slides" / f"{slug}.md", f"슬라이드: {label}", rel(src), st["method"],
                          week_readme, max_tokens=max_tokens,
                          extra_meta=f"{st['pages']}장" + (f" · OCR {st['ocr_pages']}장" if st["ocr_pages"] else ""))
        add("slides", label, files, rel(src), st["method"], stats=st)

    # 받아쓰기
    for src in sorted(folder.glob("*받아쓰기(자동).txt")):
        rid = rec_id(src.name)
        log("받아쓰기", src.name)
        md, st = transcript_to_md(src)
        label = "논문/기사 녹음" if "article" in rid else f"녹음 {rid[3:]}"
        files = write_doc(md, wdir / "transcripts" / f"{rid}.md", f"{w['n']}차시 {label} 받아쓰기 (Whisper 자동)", rel(src), "txt",
                          week_readme,
                          note="Whisper(large-v3-turbo) 자동 받아쓰기라 오인식이 많습니다. 용어 검색·맥락 파악용으로만 쓰고, 정확한 표현은 학습자료의 녹음 인용 박스와 대조하세요.",
                          max_tokens=max_tokens, extra_meta=f"길이 {st['duration']} · {st['lines']}줄")
        add("transcripts", f"{label} ({st['duration']})", files, rel(src), "txt", stats=st)

    # 코드
    for name, out_name, desc in w.get("code", []):
        src = folder / name
        (wdir / "code").mkdir(exist_ok=True)
        body = src.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n").strip() + "\n"
        header = f"# {desc}\n# 원본: {rel(src)} (수업 시간에 배포된 R 코드) · 변환일 {TODAY}\n\n"
        p = wdir / "code" / out_name
        p.write_text(header + body, encoding="utf-8")
        add("code", desc, [{"path": rel(p), "tokens": tokens(header + body), "chars": len(header + body)}], rel(src), "copy")

    # 논문읽기과제(2차시)
    if w.get("paper_assignment"):
        for name, out_name, title, how in PAPER_ASSIGNMENT:
            src = folder / name
            log("논문과제", name)
            if how == "pptx":
                md, st = pptx_to_md(src)
            elif how == "html":
                md, st = html_to_md(src)
            elif how == "docx":
                md, st = docx_to_md(src)
            else:
                md, st = pdf_to_md(src, "doc", use_ocr=use_ocr)
            files = write_doc(md, wdir / "paper_assignment" / out_name, title, rel(src), st["method"], week_readme,
                              max_tokens=max_tokens)
            add("paper_assignment", title, files, rel(src), st["method"], stats=st)

    # 원본 폴더 통계(미변환 자료)
    photos = sorted(glob.glob(str(folder / "Quick Share" / "*.jpg")))
    audio = sorted(glob.glob(str(folder / "*.wma")) + glob.glob(str(folder / "*.m4a")) + glob.glob(str(folder / "Quick Share" / "*.m4a")))
    size = sum(os.path.getsize(f) for f in glob.glob(str(folder / "**" / "*"), recursive=True) if os.path.isfile(f))
    return dict(n=w["n"], slug=w["slug"], folder=w["folder"], date=w["date"], title=w["title"], topics=w["topics"],
                entries=entries, reuse=w.get("reuse", []), skip=w.get("skip", []),
                photos=len(photos), audio=len(audio), src_bytes=size)


def process_common() -> list[dict]:
    cdir = PRIV_OUT / "common"
    cdir.mkdir(parents=True, exist_ok=True)
    entries = []
    src = SRC / "학습자료_생성_프롬프트.md"
    body = re.sub(r"C:\\Users\\[^\\]+\\", r"C:\\Users\\<사용자>\\", src.read_text(encoding="utf-8"))
    text = ("<!-- 원본: machine_learning_for_health_science/학습자료_생성_프롬프트.md 를 복사(로컬 사용자 이름만 가림). -->\n"
            + body.rstrip() + "\n")
    p = cdir / "study_material_prompt.md"
    p.write_text(text, encoding="utf-8")
    entries.append(dict(category="common", title="주차별 시험대비 학습자료 생성 프롬프트", files=[{"path": rel(p), "tokens": tokens(text), "chars": len(text)}],
                        source=rel(src), method="copy", note="", stats={}))

    refs = f"""# 교재·논문 참고 링크

> 저작권이 있는 교재와 학술지 논문 원문은 이 저장소에 넣지 않았습니다(원본 폴더에만 보관, git 제외). 아래 공식 링크를 이용하세요. 생성일 {TODAY}

| 자료 | 어디서 쓰였나 | 공식 링크 |
|---|---|---|
| James, Witten, Hastie, Tibshirani. *An Introduction to Statistical Learning with Applications in R* (ISLR, 1판) — 주교재 | 전 주차. 학습자료의 노란 박스 `[교재 보충 · ISLR p.N]` 쪽수는 1판 기준 | <https://www.statlearning.com/> (저자 공식 무료 PDF) |
| Efron, B. (2020). *Prediction, Estimation, and Attribution.* International Statistical Review 88(S1), S28–S59 (JASA 115(530), 636–655 재수록) | 1~2차시 읽기 과제, 2차시 논문 발표 | <https://doi.org/10.1111/insr.12409> · <https://doi.org/10.1080/01621459.2020.1762613> |
| Shmueli, G. (2010). *To Explain or to Predict?* Statistical Science 25(3), 289–310 | 2차시 동료 학생 발표 | <https://doi.org/10.1214/10-STS330> |
| Belkin, Hsu, Ma, Mandal (2019). *Reconciling modern machine-learning practice and the classical bias–variance trade-off.* PNAS 116(32), 15849–15854 | 3차시 학생 발표(Double descent) | <https://doi.org/10.1073/pnas.1903070116> |
| Prince, S. *Understanding Deep Learning* — 부교재(딥러닝 파트 예정) | 1차시 과목 소개에서 언급 | <https://udlbook.github.io/udlbook/> |
| Hastie, Tibshirani, Friedman. *The Elements of Statistical Learning* (ESL) — 참고서 | 1차시 과목 소개에서 언급 | <https://hastie.su.domains/ElemStatLearn/> |
"""
    p = cdir / "references.md"
    p.write_text(refs, encoding="utf-8")
    entries.append(dict(category="common", title="교재·논문 참고 링크", files=[{"path": rel(p), "tokens": tokens(refs), "chars": len(refs)}],
                        source="(직접 작성)", method="manual", note="", stats={}))
    return entries


# ---------------------------------------------------------------------------
# 인덱스 생성
# ---------------------------------------------------------------------------
CATEGORY_LABEL = {
    "study_guide_summary": "시험대비 학습자료(요약본)",
    "study_guide_full": "시험대비 학습자료(전체판)",
    "lecture_notes": "강의노트",
    "slides": "슬라이드",
    "transcripts": "녹음 받아쓰기",
    "code": "R 코드",
    "paper_assignment": "논문읽기과제",
    "common": "공통",
    "compiled": "모아보기",
}
CATEGORY_ORDER = ["study_guide_summary", "study_guide_full", "lecture_notes", "slides", "paper_assignment", "transcripts", "code"]


def is_public(entry: dict) -> bool:
    return entry["category"] in PUBLIC_CATEGORIES


def link(path_rel_root: str, from_dir_rel_root: str, text: str | None = None) -> str:
    target = os.path.relpath(path_rel_root, from_dir_rel_root or ".").replace(os.sep, "/")
    return f"[{text or Path(path_rel_root).name}]({target})"


def files_cell(files: list[dict], from_dir: str, index_path: str | None = None) -> str:
    if len(files) == 1:
        return link(files[0]["path"], from_dir)
    parts = " · ".join(link(f["path"], from_dir, f"{k+1}부") for k, f in enumerate(files))
    if index_path:
        return link(index_path, from_dir, "목차") + " · " + parts
    return parts


# ---------------------------------------------------------------------------
# 공개 범위 분리: 공개 카테고리 문서는 docs/, 그 외는 private/docs/ (같은 하위 구조)
# ---------------------------------------------------------------------------
def _rebase(path_rel: str, to_root: Path) -> Path:
    parts = Path(path_rel).parts
    if parts[:2] == ("private", "docs"):
        return to_root.joinpath(*parts[2:])
    if parts[:1] == ("docs",):
        return to_root.joinpath(*parts[1:])
    return ROOT / path_rel


def partition_scope(weeks: list[dict]):
    """주차 manifest 의 파일들을 공개/비공개 루트로 옮기고 경로를 갱신한다(이미 제자리면 그대로)."""
    for w in weeks:
        for e in w["entries"]:
            e["public"] = is_public(e)
            root = OUT if e["public"] else PRIV_OUT
            for f in e["files"]:
                cur = ROOT / f["path"]
                dest = _rebase(f["path"], root)
                if cur.resolve() != dest.resolve():
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    if cur.exists():
                        shutil.move(str(cur), str(dest))
                    f["path"] = rel(dest)
            if e.get("index"):
                old = ROOT / e["index"]
                if old.exists() and _rebase(e["index"], root).resolve() != old.resolve():
                    old.unlink()
                e.pop("index", None)
    for root in (OUT, PRIV_OUT):
        if root.exists():
            for d in sorted((p for p in root.rglob("*") if p.is_dir()), key=lambda p: -len(p.parts)):
                try:
                    d.rmdir()  # 빈 폴더만 지워짐
                except OSError:
                    pass


# ---------------------------------------------------------------------------
# 분할된 문서의 목차 파일
# ---------------------------------------------------------------------------
def _part_headings(path: str, limit: int = 14) -> str:
    """목차 파일에 쓸 파트의 절 제목(##·###). 파트가 앞 파트의 절에서 이어져 첫 ##/### 앞에 #### 소절이 있으면
    그 소절 제목도 앞에 넣는다(예: 9차시 3부 = '6.1 … 6.4' 뒤 '7. 셀프 체크리스트')."""
    heads, lead, seen_top = [], [], False
    for ln in (ROOT / path).read_text(encoding="utf-8").splitlines():
        m = re.match(r"^(#{2,3})\s+(.*)", ln)
        if m:
            heads.append(m.group(2).strip())
            seen_top = True
        elif not seen_top and (m4 := re.match(r"^#{4}\s+(.*)", ln)):
            lead.append(m4.group(1).strip())
    if heads and lead:
        heads = lead[:6] + (["…"] if len(lead) > 6 else []) + heads
    if not heads:
        for ln in (ROOT / path).read_text(encoding="utf-8").splitlines():
            m = re.match(r"^#{4}\s+(.*)", ln)
            if m:
                heads.append(m.group(1).strip())
    shown = heads[:limit]
    txt = " · ".join(h if len(h) <= 60 else h[:57] + "…" for h in shown)
    if len(heads) > limit:
        txt += f" … (+{len(heads) - limit})"
    return md_escape_cell(txt) or "—"


def write_stubs(entries: list[dict]):
    for e in entries:
        if len(e["files"]) < 2:
            e.pop("index", None)
            continue
        first = e["files"][0]["path"]
        stub_rel = re.sub(r"_part\d+(\.md)$", r"\1", first)
        if stub_rel == first:
            continue
        public = e.get("public", True)
        rows = []
        prev_top = ""
        for k, f in enumerate(e["files"], 1):
            extra = f" | `{RAW_BASE}{f['path']}` |" if public else " |"
            tops = re.findall(r"^#{2,3}\s+(.+)$", (ROOT / f["path"]).read_text(encoding="utf-8"), flags=re.M)
            label = _part_headings(f["path"])
            if not tops and prev_top:  # ##/### 없이 #### 만 있는 파트 = 앞 파트의 큰 절이 이어지는 부분
                label = md_escape_cell(f"(이어서: {prev_top[:40]}) ") + label
            prev_top = tops[-1].strip() if tops else prev_top
            rows.append(f"| [{k}부]({Path(f['path']).name}) | {label} | {f['tokens']:,}{extra}")
        root = OUT if public else PRIV_OUT
        depth = len(Path(stub_rel).relative_to(rel(root)).parts) - 1
        index_link = ("../" * depth) + "../INDEX.md"
        head_cols = "| 부 | 포함된 절(제목) | tokens | raw URL |\n|---|---|---|---|" if public else "| 부 | 포함된 절(제목) | tokens |\n|---|---|---|"
        text = "\n".join([
            "<!-- 자동 생성 목차 파일: tools/convert_sources.py -->",
            f"# {e['title']} — 목차",
            "",
            f"> 이 문서는 {len(e['files'])}부로 나뉘어 있습니다(파일당 최대 {MAX_TOKENS:,} tokens). 아래 표에서 필요한 절이 들어 있는 부를 고르세요. "
            + ("ChatGPT에는 raw URL 열의 주소를 그대로 붙여 넣으면 됩니다. " if public else "비공개 문서(로컬 전용)입니다. ")
            + f"원본: `{e['source']}` · 생성일 {TODAY} · [전체 인덱스]({index_link})",
            "",
            head_cols,
            *rows,
            "",
        ])
        (ROOT / stub_rel).parent.mkdir(parents=True, exist_ok=True)
        (ROOT / stub_rel).write_text(scrub_pii(text), encoding="utf-8")
        e["index"] = stub_rel


# ---------------------------------------------------------------------------
# 모아보기: 각 차시 학습자료의 같은 성격 섹션을 한 파일씩으로 합침 → 학기 전체를 한 URL로 검색 (공개)
# ---------------------------------------------------------------------------
COMPILED = [
    ("overviews.md", "전 차시 강의 개요 모음", ["강의 개요"], "각 차시 학습자료의 '강의 개요' 절만 모았습니다. 학기 흐름을 한눈에 볼 때."),
    ("summary_tables.md", "핵심 개념 한 장 요약표 모음", ["핵심 개념 한 장 요약표"], "질문/한 줄 답/출처 형식의 요약표. 시험 직전 복습용."),
    ("glossary.md", "용어 정리 모음 (학기 용어집)", ["용어 정리", "용어표"], "각 차시의 용어 정리 절을 모은 학기 용어집."),
    ("key_points.md", "교수님이 강조한 포인트 모음", ["교수님이 강조한 포인트"], "녹음·강의노트에서 교수님이 반복·강조한 내용(시험 관련 발언 포함)."),
    ("exam_questions.md", "예상 시험 문제와 모범 답안 모음", ["예상 시험 문제"], "객관식·단답·서술형 예상문제와 답. 근거 출처 표시 [노트]/[녹음]/[교재]/[추가]."),
    ("checklists.md", "셀프 체크리스트 모음", ["셀프 체크리스트"], "☐ 항목으로 된 자가 점검표."),
]
HEADING_RE = re.compile(r"^(#{2,4})\s+(.*)$")

# 손으로 작성해 tools/content/ 에 두는 공개 모아보기 문서: (파일명, 제목, 원본 경로, 설명, 위치)
#   위치 "front"  : 모아보기 목록(허브 2절·INDEX)의 맨 앞 — 다가오는 시험(기말)에 먼저 열 문서
#   위치 "midterm": 지난 시험(중간고사) 문서 — 허브 2절 대신 보조 색인(SPLIT_INDEX 파일) 맨 앞에 나열(INDEX에는 그대로 남음)
#   위치 ""       : 일반 모아보기(자동 모아보기 뒤)
MANUAL_COMPILED = [
    ("final_predictions.md", "기말 예상 질문 Top 45 (9~13차시 · 답안 핵심·면담 꼬리 질문·근거·프롬프트)", "tools/content/final_predictions.md",
     "2026-12-16 기말고사 대비(ChatGPT 사이트에 프롬프트만 입력하는 시험). 등급(A/B/C)별 예상 질문 45개와 각 질문의 답안 핵심·흔한 실수·근거 차시 §·면담 꼬리 질문·프롬프트 번호, 유형별 답안 틀, 4일 공부 순서, 자주 여는 URL, 그림·출력 읽기 점검표(그림을 글로 옮기는 법), 한 장 요약. AI 정리본(교수님 말씀 아님).", "front"),
    ("final_interview.md", "기말 면담(구술) 대비 — 주제별 2분 설명·꼬리 질문·연습법", "tools/content/final_interview.md",
     "면담형 기말 대비: 말하기 틀, 9~13차시 주제별 2~3분 설명 스크립트와 교수님이 이어 물을 꼬리 질문·답, 학기를 꿰는 질문, ChatGPT 면접관 연습 프롬프트, 자기 평가표, 조별 프로젝트 질문 틀, 칠판·종이 유도 연습. AI 정리본.", "front"),
    ("final_prompt_book.md", "기말 프롬프트 북 (시험 프롬프트·명령어·템플릿·F1~F45·코드·AI 리포트)", "tools/content/final_prompt_book.md",
     "시험 중에는 ChatGPT에 프롬프트만 칠 수 있으므로 외울 것은 0절의 시험 프롬프트 한 줄(허브 URL + 「시험 모드 규칙대로」 + 문항)이고 답변 규칙은 허브가 갖고 있다. 짧은 명령어(이어서·보완·검증:·정리·채점:·면접관:), ChatGPT가 번호로 찾아 쓰는 유형별 틀 P1~P9·예상 질문별 한 줄 프롬프트 F1~F45·코드 프롬프트 P6(점검 항목·R 실행 규칙), AI 사용 리포트 템플릿, 문제 상황 대처, 전날·당일 점검표, 여러 문항과 횟수 제한, 제한 조건별 대처, 맞춤 지침 설정. AI 정리본.", "front"),
    ("final_rubric.md", "기말 채점표와 모의고사 (서술 10점·면담 평가·모의고사 A/B·모의 면담 C)", "tools/content/final_rubric.md",
     "서술형 10점 채점 기준과 감점 항목, 면담 답변 평가 기준, ChatGPT 답 검증 기준, 모의고사 A(이론 100점)·B(AI 실습 50점)·모의 면담 C와 채점 포인트, 채점 프롬프트, 기계 채점 도구 안내. AI 정리본.", "front"),
    ("exam_predictions.md", "(지난 시험) 중간고사 예상 질문 Top 42 (답안 핵심·근거·프롬프트)", "tools/content/exam_predictions.md",
     "2026-10-28 중간고사(1~8차시) 대비. 등급(A/B/C)별 예상 질문 42개와 각 질문의 답안 핵심·흔한 실수·근거 차시 §·프롬프트 번호. 유형별 답안 틀, 3일 공부 순서, 자주 여는 URL. AI 정리본(교수님 말씀 아님).", "midterm"),
    ("prompt_book.md", "(지난 시험) 중간고사 프롬프트 북 (P0 세션 설정·유형별 템플릿·코드·AI 사용 리포트)", "tools/content/prompt_book.md",
     "ChatGPT에 그대로 붙여 넣는 프롬프트: 세션 설정 P0, 유형별 템플릿 P1~P9, 예상 질문별 한 줄 프롬프트 Q1~Q42, 능형·라쏘 CV 코드 프롬프트(교수님 점검 항목 내장), AI 사용 리포트 템플릿, 문제 상황 대처. AI 정리본.", "midterm"),
    ("rubric.md", "(지난 시험) 중간고사 채점표와 모의고사 (평가 기준·AI 답 검증·모의고사 A/B)", "tools/content/rubric.md",
     "서술형 10점 채점 기준과 감점 항목, 유형별 체크리스트, ChatGPT 답변 신뢰도 점검, 모의고사 A(이론 100점)·B(AI 실습 50점)와 채점 포인트, 채점 프롬프트, 기계 채점 도구 안내. AI 정리본.", "midterm"),
    ("formulas.md", "핵심 수식 정리 (LaTeX)", "tools/content/formulas.md",
     "1~8차시(중간고사 범위) 핵심 수식을 LaTeX로 정리하고 어느 차시 요약본 절에 나오는지 표시(9~13차시 수식은 각 차시 요약본의 공식 절). AI 정리본(교수님 말씀 아님).", ""),
]


def _strip_part_header(text: str) -> str:
    idx = text.find("\n---\n")
    return text[idx + 5:] if idx >= 0 else text


def _joined_doc(files: list[dict]) -> str:
    return "\n".join(_strip_part_header((ROOT / f["path"]).read_text(encoding="utf-8")) for f in files)


def _extract_sections(md: str, keywords: list[str]) -> list[str]:
    lines = md.splitlines()
    out = []
    i = 0
    while i < len(lines):
        m = HEADING_RE.match(lines[i])
        if m and any(k in m.group(2) for k in keywords) and "부록" not in m.group(2):
            level = len(m.group(1))
            j = i + 1
            while j < len(lines):
                m2 = HEADING_RE.match(lines[j])
                if m2 and len(m2.group(1)) <= level:
                    break
                j += 1
            body = "\n".join(lines[i:j]).strip()
            body = re.sub(r"<!-- page \d+ -->\n?", "", body)
            body = re.sub(r"^#{2,4}\s+", "### ", body, count=1)
            out.append(body)
            i = j
        else:
            i += 1
    return out


COMPILED_WEEKS: dict[str, set[int]] = {}   # compile_sections 가 채움: 모아보기 파일 → 절이 들어간 차시 번호


def compile_sections(weeks: list[dict], max_tokens: int) -> list[dict]:
    cdir = OUT / "compiled"
    if cdir.exists():
        shutil.rmtree(cdir)
    cdir.mkdir(parents=True)
    entries = []
    for fname, title, keywords, desc in COMPILED:
        chunks = [f"> {desc} 각 차시 학습자료(요약본, 없으면 전체판)에서 자동 추출 · 생성일 {TODAY} · [전체 인덱스](../../INDEX.md)\n"]
        found_weeks = 0
        COMPILED_WEEKS[fname] = set()
        for w in weeks:
            src_entries = [e for e in w["entries"] if e["category"] == "study_guide_summary"] or \
                          [e for e in w["entries"] if e["category"] == "study_guide_full"]
            if not src_entries:
                continue
            src = src_entries[0]
            # HTML 학습자료(10차시~)처럼 절 이름이 다른 차시는 WEEKS[n]["compiled_keywords"] 로 찾을 제목을 지정
            kws = (w.get("compiled_keywords") or {}).get(fname, keywords)
            secs = _extract_sections(_joined_doc(src["files"]), kws)
            if not secs:
                continue
            found_weeks += 1
            COMPILED_WEEKS[fname].add(w["n"])
            if src.get("public", is_public(src)):
                origin = f"[{Path(src['files'][0]['path']).name}]({os.path.relpath(src['files'][0]['path'], 'docs/compiled')})"
            else:
                origin = f"{CATEGORY_LABEL[src['category']]}(비공개, 로컬 private/ 폴더)"
            chunks.append(f"\n## {w['n']}차시 ({w['date']}) — {w['title']}\n\n_출처: {origin} · [주차 인덱스](../{w['slug']}/README.md)_\n")
            chunks.extend(sec + "\n" for sec in secs)
        if found_weeks == 0:
            continue
        files = write_doc("\n".join(chunks), cdir / fname, title, "docs/week*/study_guide_*.md", "compiled", "../INDEX.md", raw_nav=True,
                          max_tokens=max_tokens, extra_meta=f"{found_weeks}개 차시")
        entries.append(dict(category="compiled", title=title, files=files, source="각 차시 학습자료", method="compiled",
                            note=desc, stats={"weeks": found_weeks}, public=True))
    front = []
    for fname, title, src_rel, desc, place in MANUAL_COMPILED:
        src = ROOT / src_rel
        if not src.exists():
            print("경고: 수동 모아보기 원본 없음", src_rel)
            continue
        body = src.read_text(encoding="utf-8").strip() + "\n"
        # 코드 블록 안의 '#'(주석·마크다운 예시)은 제목이 아니므로 건드리지 않고 제목 단계만 한 단계 내린다
        out_lines, in_code = [], False
        for ln in body.splitlines(keepends=True):
            if ln.lstrip().startswith("```"):
                in_code = not in_code
            elif not in_code:
                ln = re.sub(r"^(#{1,5})\s", lambda m: "#" * (len(m.group(1)) + 1) + " ", ln)
            out_lines.append(ln)
        body = "".join(out_lines)
        files = write_doc(body, cdir / fname, title, src_rel, "manual", "../INDEX.md", max_tokens=max_tokens, raw_nav=True)
        entry = dict(category="compiled", title=title, files=files, source=src_rel, method="manual",
                     note=desc, stats={}, public=True, place=place)
        (front if place == "front" else entries).append(entry)
    return front + entries


# ---------------------------------------------------------------------------
# 주차 README (공개용 docs/… 와 전체 목록용 private/docs/…)
# ---------------------------------------------------------------------------
def _entries_table(entries: list[dict], from_dir: str) -> list[str]:
    out = ["| 유형 | 문서 | 파트 | 분량(tokens) | 원본 | 비고 |", "|---|---|---|---|---|---|"]
    for cat in CATEGORY_ORDER:
        for e in [e for e in entries if e["category"] == cat]:
            tot = sum(f["tokens"] for f in e["files"])
            note = e.get("note") or ""
            if e["stats"].get("ocr_pages"):
                note = (note + " · " if note else "") + f"OCR {e['stats']['ocr_pages']}쪽"
            out.append(f"| {CATEGORY_LABEL[cat]} | {e['title']} | {files_cell(e['files'], from_dir, e.get('index'))} | {tot:,} | `{Path(e['source']).name}` | {note} |")
    return out


def write_week_readme(w: dict):
    pub = [e for e in w["entries"] if e.get("public")]
    priv = [e for e in w["entries"] if not e.get("public")]
    head = f"# {w['n']}차시 ({w['date']}) — {w['title']}"
    kw = " · ".join(f"`{t}`" for t in w["topics"])

    # 공개용
    wdir = f"docs/{w['slug']}"
    out = [head, "",
           f"> 변환 생성일 {TODAY} · [전체 인덱스](../../INDEX.md) · [주제별 찾기](../../TOPICS.md) · [모아보기](../compiled/)", "",
           "## 이번 차시 키워드", "", kw, ""]
    colls = [(fn, lbl) for fn, lbl in (("exam_questions.md", "예상 시험 문제 모음"), ("key_points.md", "강조 포인트 모음"))
             if w["n"] in COMPILED_WEEKS.get(fn, ())]
    if w.get("exam_focus") and w.get("exam_label"):  # 중간고사 이후(기말 범위) 차시
        out += [f"## 시험 포인트 ({w['exam_label']})", "",
                w["exam_focus"] + " — 문항별 답안 핵심은 [기말 예상 질문](../compiled/final_predictions.md), 말로 설명하는 연습은 [면담 대비](../compiled/final_interview.md), "
                + (("연습 문제는 " + "과 ".join(f"[{lbl}](../compiled/{fn})" for fn, lbl in colls) + f"의 `{w['n']}차시` 절.") if colls else ""), ""]
    elif w.get("exam_focus"):
        out += ["## 시험 포인트 (2026-10-28 중간고사)", "",
                w["exam_focus"] + " — 문항별 답안 핵심은 [예상 시험 질문](../compiled/exam_predictions.md), 보낼 프롬프트는 [프롬프트 북](../compiled/prompt_book.md), 자기 채점은 [채점표](../compiled/rubric.md).", ""]
    out += ["## 공개 문서 (시험대비 학습자료 요약본" + (" — HTML 학습자료 본문, 녹음 전사 제외" if any(e.get("method") == "html-guide" for e in pub) else "") + ")", ""]
    if pub:
        out += _entries_table(pub, wdir)
    else:
        out.append("이 차시에는 요약본이 없습니다(전체판만 작성됨). 핵심 내용은 [모아보기](../compiled/)의 각 문서에서 `" + f"{w['n']}차시" + "` 절을 보세요.")
    counts = Counter(CATEGORY_LABEL[e["category"]] for e in priv)
    out += ["", "## 비공개 자료", "",
            "전체판·강의노트·슬라이드·녹음 받아쓰기·논문과제·코드는 저작권과 개인정보 때문에 공개하지 않습니다"
            + (f" (로컬 `private/` 폴더에 {', '.join(f'{k} {v}건' for k, v in counts.items())})." if counts else "."), ""]
    (OUT / wdir.split("/", 1)[1]).mkdir(parents=True, exist_ok=True)
    (ROOT / wdir / "README.md").write_text(scrub_pii("\n".join(out) + "\n"), encoding="utf-8")

    # 비공개(전체 목록)용
    pdir = f"private/docs/{w['slug']}"
    out = [head + " — 전체 목록 (비공개)", "",
           f"> 원본 폴더 `machine_learning_for_health_science/{w['folder']}/` ({w['src_bytes']/1e6:,.0f} MB, 사진 {w['photos']}장, 녹음 {w['audio']}개) · 변환 생성일 {TODAY} · [전체 인덱스(비공개)](../../INDEX.md) · [공개 README](../../../{wdir}/README.md)", "",
           "## 이번 차시 키워드", "", kw, "", "## 변환된 문서 (공개 + 비공개)", ""]
    out += _entries_table(w["entries"], pdir)
    photos_readme = PRIV_OUT / w["slug"] / "photos" / "README.md"
    if photos_readme.exists():
        out += ["", f"## 칠판 사진", "", f"[photos/README.md](photos/README.md) — 썸네일 {w['photos']}장, 촬영 시각, AI 판서 설명 (`python3 tools/photos.py`로 생성)"]
    if w.get("reuse"):
        out += ["", "## 다른 주차에서 이미 변환된 자료 (이 폴더에도 같은 원본이 있음)", "", "| 원본 | 변환 문서 |", "|---|---|"]
        for name, target in w["reuse"]:
            tgt = next((f["path"] for ww in CURRENT_WEEKS for e in ww["entries"] for f in e["files"][:1]
                        if f["path"].endswith("/" + target.split("/", 1)[1])), None)
            out.append(f"| `{name}` | {link(tgt, pdir) if tgt else target} |")
    out += ["", "## 변환하지 않은 원본", "", "| 원본 | 사유 |", "|---|---|"]
    if w["audio"]:
        out.append(f"| 녹음 파일 {w['audio']}개 (.wma/.m4a) | 용량·저작권. 내용은 `transcripts/` 받아쓰기로 대체 |")
    if w["photos"]:
        if photos_readme.exists():
            out.append(f"| 칠판 사진 {w['photos']}장 (Quick Share/*.jpg) | 원본 대신 [photos/README.md](photos/README.md)에 1280px 썸네일·촬영 시각·AI 판서 설명을 둠(비공개) |")
        else:
            out.append(f"| 칠판 사진 {w['photos']}장 (Quick Share/*.jpg) | `python3 tools/photos.py`로 썸네일·설명 표를 만들 수 있음(비공개) |")
    for name, why in w.get("skip", []):
        out.append(f"| `{name}` | {why} |")
    out.append("| `.fablize/` | 학습자료 생성 도구의 작업 기록(goals.json, ledger.jsonl) — 학습 내용 아님 |")
    (ROOT / pdir).mkdir(parents=True, exist_ok=True)
    (ROOT / pdir / "README.md").write_text(scrub_pii("\n".join(out) + "\n"), encoding="utf-8")


CURRENT_WEEKS: list[dict] = []


# ---------------------------------------------------------------------------
# 전체 인덱스 (공개 INDEX.md / 비공개 private/INDEX.md), llms.txt
# ---------------------------------------------------------------------------
def write_index(weeks: list[dict], common: list[dict], compiled: list[dict]):
    # ---- 공개 ----
    pub_files = [f for w in weeks for e in w["entries"] if e.get("public") for f in e["files"]] + [f for e in compiled for f in e["files"]]
    out = ["# 전체 문서 인덱스 — 보건학을 위한 기계학습 (2026-2)", "",
           f"> 자동 생성 {TODAY} (`python3 tools/convert_sources.py --index-only`) · 공개 문서 {len(pub_files)}개 · 총 {sum(f['tokens'] for f in pub_files):,} tokens · "
           f"파일 하나는 최대 {MAX_TOKENS:,} tokens(ChatGPT 웹에서 한 번에 읽히는 크기) · 공개 범위: 시험대비 학습자료 **요약본**과 **모아보기**만 "
           f"(전체판·강의노트·슬라이드·받아쓰기·논문과제는 비공개)", "",
           f"> **ChatGPT에는 URL 하나만**: `{RAW_BASE}llms.txt` 를 주면 그 안의 색인을 보고 알맞은 문서를 찾아 읽습니다(README의 질문 템플릿 참고). "
           f"{SPLIT_INDEX['label']}의 파트별 절 색인은 허브가 링크하는 [{SPLIT_INDEX['file']}]({SPLIT_INDEX['file']})에 있습니다.", "",
           "## 0. 모아보기 (학기 전체를 한 파일로)", "", "| 문서 | 내용 | 파트 |", "|---|---|---|"]
    for e in compiled:
        out.append(f"| **{e['title']}** | {e['note']} | {files_cell(e['files'], '', e.get('index'))} |")
    out += ["", "## 1. 주차별 요약본", "", "| 차시 | 날짜 | 주제 | 요약본 | tokens |", "|---|---|---|---|---|"]
    for w in weeks:
        es = [e for e in w["entries"] if e.get("public")]
        if es:
            e = es[0]
            cell = link(e.get("index") or e["files"][0]["path"], "", f"{len(e['files'])}부" if len(e["files"]) > 1 else "요약본")
            tok = f"{sum(f['tokens'] for f in e['files']):,}"
        else:
            cell, tok = "요약본 없음 (모아보기 참고)", "—"
        out.append(f"| [{w['n']}차시](docs/{w['slug']}/README.md) | {w['date']} | {w['title']} | {cell} | {tok} |")
    out += ["", "## 2. 주차별 상세 (공개 파일)", ""]
    for w in weeks:
        out += [f"### {w['n']}차시 ({w['date']}) — {w['title']}", "", f"키워드: {' · '.join(w['topics'])}  ",
                f"주차 인덱스: [docs/{w['slug']}/README.md](docs/{w['slug']}/README.md)", ""]
        es = [e for e in w["entries"] if e.get("public")]
        if es:
            out += ["| 문서 | 파일 | tokens |", "|---|---|---|"]
            for e in es:
                for f in e["files"]:
                    out.append(f"| {e['title']} | {link(f['path'], '')} | {f['tokens']:,} |")
        else:
            out.append("공개 파일 없음(요약본 미작성). 모아보기 문서의 해당 차시 절을 보세요.")
        out.append("")
    ex = next((f["path"] for e in compiled for f in e["files"]), "docs/compiled/glossary.md")
    out += ["## 3. ChatGPT에 붙여 넣을 raw URL 규칙", "", f"`{RAW_BASE}` + 위 표의 파일 경로. 예:", "", f"```\n{RAW_BASE}{ex}\n```", ""]
    (ROOT / "INDEX.md").write_text(scrub_pii("\n".join(out) + "\n"), encoding="utf-8")

    # ---- 비공개(전체) ----
    all_files = [f for w in weeks for e in w["entries"] for f in e["files"]]
    out = ["# 전체 문서 인덱스 (비공개 · 로컬 전용) — 보건학을 위한 기계학습 (2026-2)", "",
           f"> 자동 생성 {TODAY} · 주차 문서 {len(all_files)}개({sum(f['tokens'] for f in all_files):,} tokens) + 모아보기 + 공통. "
           f"이 폴더(`private/`)는 .gitignore 로 제외되어 GitHub에 올라가지 않습니다. 공개 인덱스: [../INDEX.md](../INDEX.md)", "",
           "## 0. 모아보기 (공개)", "", "| 문서 | 파트 |", "|---|---|"]
    for e in compiled:
        out.append(f"| **{e['title']}** | {files_cell(e['files'], 'private', e.get('index'))} |")
    out += ["", "## 1. 공통 자료", "", "| 문서 | 내용 |", "|---|---|"]
    for e in common:
        out.append(f"| {link(e['files'][0]['path'], 'private')} | {e['title']} |")
    out += ["", "## 2. 주차 × 자료 유형", "", "| 차시 | 날짜 | 주제 | 요약본 | 전체판 | 강의노트 | 슬라이드 | 받아쓰기 | 기타 |", "|---|---|---|---|---|---|---|---|---|"]
    for w in weeks:
        def cnt(cat):
            es = [e for e in w["entries"] if e["category"] == cat]
            if not es:
                return "—"
            nfiles = sum(len(e["files"]) for e in es)
            first = es[0].get("index") or es[0]["files"][0]["path"]
            label = f"{len(es)}개" if cat in ("slides", "transcripts") else (f"{nfiles}부" if nfiles > 1 else "1")
            return link(first, "private", label)
        extras = []
        if any(e["category"] == "paper_assignment" for e in w["entries"]):
            extras.append(link(f"private/docs/{w['slug']}/paper_assignment", "private", "논문과제"))
        if any(e["category"] == "code" for e in w["entries"]):
            extras.append(link(f"private/docs/{w['slug']}/code", "private", "R코드"))
        out.append(f"| [{w['n']}차시](docs/{w['slug']}/README.md) | {w['date']} | {w['title']} | {cnt('study_guide_summary')} | {cnt('study_guide_full')} | {cnt('lecture_notes')} | {cnt('slides')} | {cnt('transcripts')} | {' · '.join(extras) or '—'} |")
    out += ["", "## 3. 주차별 상세 목록", ""]
    for w in weeks:
        out += [f"### {w['n']}차시 ({w['date']}) — {w['title']}", "", "| 유형 | 문서 | 파일 | tokens | 공개 |", "|---|---|---|---|---|"]
        for cat in CATEGORY_ORDER:
            for e in [e for e in w["entries"] if e["category"] == cat]:
                for f in e["files"]:
                    out.append(f"| {CATEGORY_LABEL[cat]} | {e['title']} | {link(f['path'], 'private')} | {f['tokens']:,} | {'공개' if e.get('public') else '비공개'} |")
        out.append("")
    PRIV.mkdir(parents=True, exist_ok=True)
    (PRIV / "INDEX.md").write_text(scrub_pii("\n".join(out) + "\n"), encoding="utf-8")


HUB_BUDGET_TOKENS = 12000   # 허브 파일 자체가 한 번에 읽히도록(문서 한도 이하). 시험 모드 블록 때문에 10,000 → 11,000, 2026-12-14 시험 모드 규칙 전체를 허브가 들고 있게 되어 11,000 → 12,000(문서 한도와 같음)
# 13차시가 되자 차시별 절 색인 전체가 허브 한도를 넘어(2026-12-12 측정 15,800 tokens), 지난 시험 범위의 자세한 절 색인은
# 보조 색인 파일로 옮긴다. 허브에는 그 차시들의 제목·키워드와 보조 색인 링크만 남는다.
SPLIT_INDEX = dict(file="llms-midterm.txt", weeks=set(range(1, 9)), label="중간고사 범위(1~8차시)")
_TRAILING_REF = re.compile(r"\s*\([^()]*\d[^()]*\)\s*$")   # 끝의 (S22–S25, 칠판 18:37) 같은 참조 괴호

# 시험 모드: 허브 맨 위에 붙는 블록. 시험이 끝나면 EXAM_MODE = None 으로 두고 --index-only 로 재생성하면 빠진다.
#   docs  : MANUAL_COMPILED 의 파일명 → 허브에서 "먼저 열 문서"로 안내
#   links : (저장소 경로, 설명) — 시험 공지 원문·점검표·실습형처럼 바로 열 요약본 파트
# write_topics_ai 가 채운다: [(파일명, "1~12절"), …] — 허브 1절과 보조 색인이 키워드 색인의 모든 부를 가리키도록
TOPIC_FILES: list[tuple[str, str]] = []

# 2026-10-28 중간고사 때 쓴 설정(기록·재사용용). 기말 시험 모드를 만들 때 이 틀을 복사해 범위·문서·링크를 바꾼다.
MIDTERM_EXAM_MODE = dict(
    title="2026-10-28(수) 중간고사",
    facts=("범위 1~8차시(\"라쏘까지, 라쏘하고 릿지까지\") · 221동(호실은 ETL) · 랩탑 지참 · AI 허용(ChatGPT Edu 기본) · "
           "해답지에 AI 사용 리포트(프롬프트 2~3개·사용 방식·결과) · AI 미사용 감점 없음 · 원문 8차시 §1·§5-0"),
    docs=["exam_predictions.md", "prompt_book.md", "rubric.md"],
    rule=("시험 질문을 받으면 ① 「예상 시험 질문」에서 같은 Q의 **답안 핵심**을 빠짐없이 넣고 ② 근거 §의 요약본 파트를 열어 교수님 표현을 인용하며 "
          "③ 코드 요청이면 점검 항목(★라쏘/능형 명시·고정 ★넓은 로그 λ 격자·U자 CV 곡선, 격자 끝이면 확대 ★표준화 ★고른 λ로 전체 재적합 ★seed)을 지키고 확인 결과를 끝에 적는다 "
          "④ \"채점:\" 요청은 채점표 기준 10점 채점."),
    links=[("docs/week08_20261022/study_guide_summary_part03.md", "시험 공지 원문 §5-0"),
           ("docs/week08_20261022/study_guide_summary_part02.md", "점검표 §2.16"),
           ("docs/week08_20261022/study_guide_summary_part07.md", "실습형 6-4")],
)
# 2026-12-16 기말고사 설정(2026-12-12 작성, 2026-12-14 개편). 시험 중에는 ChatGPT 사이트에 프롬프트만 입력할 수 있다
# (다른 탭·파일 업로드 불가, 이미지도 불가로 가정 — 사용자 확인 2026-12-14). 사람은 짧은 시험 프롬프트(허브 URL + "시험 모드 규칙대로"
# + 문항)만 치므로 답변 규칙·여러 문항 정리 형식·짧은 명령은 모두 rules 에 두고 허브가 들고 있게 한다(프롬프트 북 0절이 이 규칙을 가리킨다).
#   rules     : 허브 시험 모드 블록의 번호 규칙(0절 사용 규칙보다 우선)
#   doc_notes : docs 의 문서마다 "언제 여는가" — 문항마다 모든 문서를 열지 않게
# ETL 공지로 범위·형식이 정해지면 facts 와 final_predictions.md 0절 표를 고치고 --index-only.
FINAL_EXAM_MODE = dict(
    title="2026-12-16(수) 기말고사",
    facts=("ChatGPT(서울대 Edu) 사이트에 **프롬프트만 입력**하는 시험 — 다른 탭·파일 업로드 불가, 이미지 첨부도 불가로 가정(사용자 확인 2026-12-14), "
           "프롬프트 입력 횟수 제한 가능 · 범위(추정) 중간고사 이후 9~13차시(누적 여부는 ETL) · 면담 병행 여부는 미정(9차시 녹음 00:59 \"면담으로 시험을 대신할까?\") · "
           "원문 9차시 요약본 §1·§5.1, 13차시 마지막 공지"),
    rules=[
        "사용자는 시험 중이라 이 대화에 프롬프트만 입력할 수 있다(다른 탭·파일 업로드·이미지 첨부 불가, 입력 횟수 제한 가능). "
        "되묻거나 확인을 구하지 말고 한 번에 끝까지 답하며, 필요한 문서는 바로 연다. 문서는 이 허브에 적힌 전체 raw URL로 연다(문서 안의 상대 링크 대신).",
        "문항마다 ① 아래 「기말 예상 질문」에서 같은 주제의 F가 든 파트를 열어 그 F의 **답안 핵심**을 빠짐없이 넣고 "
        "② 그 F의 '근거' §가 든 학습자료 파트(3절 색인)를 열어 교수님 표현을 인용한다. 맞는 F가 없으면 1·3절 색인과 키워드 색인으로 찾는다.",
        "답 순서: 결론 한 줄 → 목적함수(무엇을 최소화·최대화하나, 조절모수)와 그 이유 → 근거(유도는 단계별, 계산은 중간값 표와 극한·특수 경우 검산) "
        "→ 수업 표현 인용 → 한계·가정 → 출처(\"N차시 §x.y\", 10차시는 「슬라이드 제목」).",
        "자료에 없으면 \"자료에 없음\"이라고 밝히고 문장 앞에 [일반]을 붙여 일반 지식으로 보충한다(0절 4번 대신 — 답을 비워 두지 않는다).",
        "코드는 R로 쓰되 실행하지 않은 결과 숫자는 지어내지 말고 \"미실행\"이라고 쓴다. 숫자가 꼭 필요하면 Python 도구로 같은 계산을 실제로 하고 "
        "\"Python 검산\"이라고 표시하며, 문제에 출력이 주어지면 그 출력만 근거로 해석한다. 점검 항목(손실·벌점, 조절모수 격자와 CV — 최적값이 격자 끝이면 확대, "
        "표준화, seed, 패키지 모수 방향 — e1071 cost는 ISLR의 C와 반대, 생존분석 δ 코딩·PH 가정)은 「기말 프롬프트 북」 3절의 해당 P6를 따른다.",
        "그림·출력 문항은 사용자가 글로 옮긴 축·범례·값을 근거로 「기말 예상 질문」 13절 순서대로 읽고, 모자란 정보는 가정을 밝히고 답한다.",
        "문항이 2개 이상이면 이 순서로 정리한다: 맨 앞 `## [정리] 요약표`(| 문항 | F번호(없으면 F없음) | 결론 한 줄 | 키워드 3~5개 | 출처 | 확신도 상·중·하 |) "
        "→ 문항마다 `## 문항 n · F번호 — 제목` 아래 3번 순서의 답 → `## [정리] 남은 일`(확신도 하·자료에 없음·검산할 숫자). "
        "문항당 분량은 4개 이하 25줄, 5~8개 15줄, 9개 이상 8줄 이내(계산 중간값 표는 줄이지 않는다). "
        "끊길 것 같으면 요약표와 앞 문항부터 완성하고 마지막 줄에 \"완료: 문항 …, 남은 문항: …\"을 적는다.",
        "답 끝에 `연 문서:` 한 줄로 이번 답에서 실제로 연 파트(예: 예상 질문 6/7, 13차시 2/6)와 열지 못한 URL을 적는다.",
        "짧은 명령: `이어서` = 끊긴 곳부터 같은 형식으로 · `보완 n` = 문항 n의 근거 파트를 더 열어 빠진 핵심·목적함수·한계를 채움 · "
        "`검증:` + 내 답 = `## [정리] 판정표`(| 문항 | F번호 | 맞음·보완·틀림 | 빠진 핵심 | 출처 |) 뒤 문항별로 틀린 문장 → 고친 답(내 문장을 살려서) · "
        "`정리` = 문항별 제출용 답안(결론 → 목적함수 → 이유 → 한계) + `## [정리] AI 사용 리포트`(「기말 프롬프트 북」 4절 형식, 내가 판단할 부분은 [ ]) · "
        "`채점:` + 내 답 = 「기말 채점표」 1~4절 기준 10점 · `면접관:` + 주제 = 「기말 면담 대비」처럼 질문 하나씩·꼬리 질문·평가 · "
        "`F38`처럼 F 번호 = 그 예상 질문을 「기말 프롬프트 북」 2절 한 줄 프롬프트대로.",
    ],
    docs=["final_predictions.md", "final_prompt_book.md", "final_rubric.md", "final_interview.md"],
    doc_notes={"final_predictions.md": "문항마다 먼저 — 같은 주제의 F가 든 파트 하나",
               "final_prompt_book.md": "코드 문항(3절 P6)·유형별 틀(1절 P1~P9)·F 한 줄 프롬프트(2절)·AI 사용 리포트(4절)가 필요할 때",
               "final_rubric.md": "`채점:`일 때(1~4절 기준)",
               "final_interview.md": "`면접관:`일 때"},
    links=[("docs/week09_20261104/study_guide_summary_part02.md", "9차시 §3 요약표·§5 강조·평가 발언"),
           ("docs/week13_20261202/study_guide_summary_part04.md", "13차시 강조 Top 14·던진 질문·계산 연습 1–18"),
           ("docs/week12_20261125/study_guide_summary_part05.md", "12차시 §4-1~4-4 요약·강조·서술형"),
           ("docs/week11_20261118/study_guide_summary_part03.md", "11차시 §3.1~3.4 공식·헷갈리는 포인트")],
)
EXAM_MODE: dict | None = FINAL_EXAM_MODE   # 중간고사 뒤 None(2026-12-12) → 기말 시험 모드(2026-12-12). 기말이 끝나면 None


# 허브 색인을 짧게 쓸 때(HTML 학습자료 차시) 빼는 제목: 표지·섹션 구분·목차·이어지는 슬라이드·사용법
_HUB_SKIP = re.compile(r"^(?:[\d.]+\s+)?(?:표지|섹션:|Outline$|요약$|Background|이 자료 사용법|이 자료를 읽는 법|출처 표시 방법)|\(계속\)")


def _hub_headings(path: str, max_len: int, compact: bool = False) -> list[str]:
    """허브 색인에 넣을 절 제목(### · ####). compact=True 는 슬라이드 단위 제목이 많은 HTML 학습자료용:
    슬라이드 번호·영문 병기·[Claude …] 꼬리표를 떼고, 표지·(계속) 같은 제목은 빼고, 중복을 없앤다."""
    heads = []
    for ln in (ROOT / path).read_text(encoding="utf-8").splitlines():
        m = re.match(r"^(#{3,4})\s+(.*)", ln)
        if not m:
            continue
        t = m.group(2).strip()
        if "시험 대비 학습자료" in t or "시험대비 학습자료" in t:
            continue
        t = _TRAILING_REF.sub("", t)
        if compact:
            t = re.sub(r"^\d+\.\s+", "", t)                              # 슬라이드 번호 "12. " (1.1·4-1. 같은 절 번호는 둠)
            if _HUB_SKIP.search(t):
                continue
            t = re.sub(r"^\[[^\]]*\]\s*", "", t)                        # [Claude 정리] 같은 꼬리표
            t = re.sub(r"\s*\([A-Za-z][A-Za-z ,&/'-]{6,}\)", "", t)      # 영문 병기 "(Smoothing Splines)"
            t = re.sub(r"\s*\$[^$]*\$", "", t)                          # 제목 속 수식
        t = re.sub(r"\s*[—–:-]\s*$", "", t).strip()
        if len(t) > max_len:
            t = t[: max_len - 1] + "…"
        if t and not (compact and t in heads):
            heads.append(t)
    return heads


def _compiled_coverage(files: list[dict]) -> list[str]:
    """모아보기 각 부에 들어 있는 차시 목록. 앞 부에서 이어지는 차시(부 머리에 ## 제목이 없는 경우)도 포함."""
    out = []
    last = None
    for f in files:
        body = _strip_part_header((ROOT / f["path"]).read_text(encoding="utf-8"))
        ws = re.findall(r"^## (\d+)차시", body, flags=re.M)
        first_line = next((ln for ln in body.splitlines() if ln.strip()), "")
        cont = last if (last and not re.match(r"^## \d+차시", first_line)) else None
        cover = ([cont] if cont else []) + [w for w in ws if w != cont]
        out.append("·".join(cover) + "차시" if cover else "")
        if ws:
            last = ws[-1]
    return out


# 모아보기 파트의 절 제목 중 모든 차시에 되풀이되는 이름(허브에 써도 길잡이가 되지 않음)
_GENERIC_HEADS = tuple(k for _, _, kws, _ in COMPILED for k in kws) + ("객관식", "단답형", "서술형", "실습형", "정리", "비교")


def _week_index_lines(w: dict, max_len: int, compact_len: int) -> list[str]:
    """차시 하나의 색인: 제목 · 키워드 · 공개 요약본 파트별 raw URL과 절 제목."""
    out = [f"### {w['n']}차시 ({w['date']}) — {w['title']}", "", "키워드: " + " · ".join(w["topics"])]
    pub = [e for e in w["entries"] if e.get("public") and e["category"] == "study_guide_summary"]
    if not pub:
        return out + ["", "- 요약본 없음. 2절 모아보기 문서의 해당 차시 절을 보세요.", ""]
    for e in pub:
        n = len(e["files"])
        html = e.get("method") == "html-guide"
        for k, f in enumerate(e["files"], 1):
            tag = f"({k}/{n}) " if n > 1 else ""
            heads = _hub_headings(f["path"], compact_len if html else max_len, compact=html)
            out += ["", f"- {tag}{RAW_BASE}{f['path']}"] + (["  절: " + " · ".join(heads)] if heads else [])
    return out + [""]


def _part_span(path: str) -> str:
    """시험 문서 파트의 내용 범위 라벨: 번호 붙은 절(§0–1)과 문항 번호(F1–F4, I1–I8). 허브 시험 모드 절에서 파트를 고르게 한다."""
    p = ROOT / path
    if not p.exists():
        return ""
    text = p.read_text(encoding="utf-8")
    heads = re.findall(r"^#{2,4} (\d+)\. (.+)$", text, flags=re.M)
    secs = [int(n) for n, _ in heads]
    out = [f"§{secs[0]}" + (f"–{secs[-1]}" if secs[-1] != secs[0] else "")] if secs else []
    ids_out = []
    for pat, tag in ((r"^\*\*F(\d+) \[", "F"), (r"^\*\*Q(\d+) \[", "Q"), (r"^#{2,5} I(\d+)\. ", "I")):
        ids = [int(x) for x in re.findall(pat, text, flags=re.M)]
        if ids:
            ids_out.append(f"{tag}{min(ids)}" + (f"–{tag}{max(ids)}" if max(ids) != min(ids) else ""))
    if ids_out and heads:  # 번호만으로는 주제를 모르므로 절 이름(— 앞, 12자까지)을 붙인다: "§5 트리와 앙상블 F18–F24"
        names = [re.split(r"\s+[—–]\s+|\s*\(", t)[0].strip() for _, t in heads]
        out.append("·".join(n if len(n) <= 12 else n[:11] + "…" for n in names if n))
    return " ".join(out + ids_out)


def _split_only_parts(e: dict, coverage: list[str]) -> set[int]:
    """시험 모드일 때 허브 2절 대신 보조 색인에 둘 모아보기 파트 번호(1부터): 1~8차시(SPLIT_INDEX)만 든 자동 모아보기 파트.
    허브 분량을 시험 모드 규칙에 쓰기 위해서다 — 1~8차시 문항이면 허브 → 보조 색인 → 파트로 한 번 더 간다."""
    if not EXAM_MODE or e.get("method") == "manual":
        return set()
    split_w = {str(n) for n in SPLIT_INDEX["weeks"]}
    return {k for k, cov in enumerate(coverage, 1) if cov and set(re.findall(r"\d+", cov)) <= split_w}


def _manual_doc_lines(e: dict) -> list[str]:
    """수동 모아보기 문서 하나: 제목 — 설명 + 파트별 raw URL."""
    n = len(e["files"])
    return [f"- **{e['title']}** — {e['note']}"] + [
        "  - " + (f"({k}/{n}) " if n > 1 else "") + RAW_BASE + f["path"] for k, f in enumerate(e["files"], 1)]


def _build_split_index(weeks: list[dict], max_len: int, compiled: list[dict] | None = None) -> str:
    """허브에서 떼어 낸 차시들의 자세한 절 색인(보조 색인 파일). 지난 시험 문서(MANUAL_COMPILED 위치 "midterm")도 맨 앞에 둔다."""
    split = [w for w in weeks if w["n"] in SPLIT_INDEX["weeks"]]
    out = [f"# {SPLIT_INDEX['label']} 절 색인 — 「보건학을 위한 기계학습」 허브의 보조 색인", "",
           f"> 허브 {RAW_BASE}llms.txt 의 3절에서 이 차시들은 제목만 두고, 키워드·파트별 raw URL·절 제목은 여기에 둡니다. "
           f"생성 {TODAY} · 사용 규칙은 허브 0절과 같습니다(고른 파트를 끝까지 읽고 \"N차시 요약본 §x.y\"로 출처 표시).", ""]
    past = [e for e in (compiled or []) if e.get("place") == "midterm"]
    if past:
        out += ["## 중간고사(2026-10-28, 지난 시험) 대비 문서", "",
                "1~8차시 문제를 연습할 때: 예상 질문 Top 42(답안 핵심) → 프롬프트 북(P0·Q1~Q42·능형·라쏘 코드) → 채점표·모의고사.", ""]
        for e in past:
            out += _manual_doc_lines(e)
        out.append("")
    moved = []
    for e in compiled or []:
        if e.get("place") != "midterm" and e.get("method") != "manual":
            cov = _compiled_coverage(e["files"])
            moved += [(e, k, cov[k - 1]) for k in sorted(_split_only_parts(e, cov))]
    if moved:
        out += [f"## {SPLIT_INDEX['label']} 모아보기 파트 (허브 2절에서 옮김)", "",
                "허브 2절에는 9~13차시가 든 파트만 둡니다. 1~8차시만 든 모아보기 파트는 여기서 고릅니다.", ""]
        out += [f"- {e['title']} ({k}/{len(e['files'])}) {cov} → {RAW_BASE}{e['files'][k - 1]['path']}" for e, k, cov in moved]
        out.append("")
    if past or moved:
        out += ["## 차시별 요약본 절 색인", ""]
    for w in split:
        out += _week_index_lines(w, max_len, 24)
    out += [f"- 허브로 돌아가기: {RAW_BASE}llms.txt · 키워드 색인: " + " · ".join(RAW_BASE + nm for nm, _ in TOPIC_FILES or [("llms-topics.txt", "")]), ""]
    return "\n".join(out)


def _build_hub(weeks: list[dict], compiled: list[dict], max_len: int, compact_len: int = 24, split_kw: bool = True,
               compiled_heads: bool = True, mid_len: int | None = None) -> str:
    """split_kw=False 이면 보조 색인으로 뗀 차시(1~8)의 키워드 줄도 허브에서 빼고 제목만 둔다(키워드는 보조 색인에 있음).
    compiled_heads=False 이면 2절 모아보기 파트별 '절:' 줄(모아보기에 든 절 이름)을 뺀다(차시 범위 표시는 남음).
    mid_len 이 있으면 그 차시들(1~8)의 제목을 mid_len 자로 줄인다(전체 제목은 보조 색인에 있음)."""
    repo_url = f"https://github.com/{GITHUB_REPO}"
    past_docs = [e for e in compiled if e.get("place") == "midterm"]
    no_summary = [w["n"] for w in weeks if w["n"] not in SPLIT_INDEX["weeks"]
                  and not any(e.get("public") and e["category"] == "study_guide_summary" for e in w["entries"])]
    out = [
        "# 보건학을 위한 기계학습 (서울대 보건대학원 2026-2) — 학습 문서 허브 (llms.txt)",
        "",
        f"> 이 파일 하나만 알려 주면 AI 어시스턴트가 질문에 맞는 문서를 스스로 찾아 읽을 수 있게 만든 안내서입니다. "
        f"생성 {TODAY} · 저장소 {repo_url} · 모든 문서는 Markdown, 파일당 {MAX_TOKENS:,} tokens 이하 · "
        f"모든 URL은 `{RAW_BASE}` 로 시작합니다.",
        "",
        "## 0. AI 어시스턴트 사용 규칙",
        "",
        "1. 질문을 읽고 아래 「1. 질문 유형별 안내」와 「3. 차시별 요약본 색인」에서 가장 맞는 문서를 1~3개 고른다. 어느 차시인지 모르면 색인의 절 제목(§)과 키워드로 찾고, 그래도 모르면 모아보기(용어집·요약표)를 먼저 연다.",
        "2. 고른 문서의 raw URL을 열어 본문을 끝까지 읽는다. (k/n)으로 나뉜 문서는 색인에 적힌 절 제목을 보고 필요한 부(part)만 연다. "
        f"{SPLIT_INDEX['label']}는 3절에 제목만 있으므로 보조 색인 {RAW_BASE}{SPLIT_INDEX['file']} 를 열어 파트를 고른다"
        + (" (중간고사 대비 문서 3종도 그 파일 맨 앞)." if past_docs else "."),
        "3. 읽은 내용을 근거로 답하고, 끝에 출처를 \"N차시 요약본 §2.3 제목\" 또는 \"용어집 (1/2)\" 형식으로 밝힌다.",
        "4. 문서에 없는 내용은 추측하지 말고 \"제공된 자료에 없음\"이라고 말한다. 전체판·강의노트·녹음 받아쓰기·슬라이드 원문은 비공개여서 여기에 없다.",
        "5. 요약본의 출처 표기: [노트]=강의노트, [녹음k mm:ss]=녹음 시각, [교재 p.N]=ISLR 1판 쪽수, [추가]=AI 보충(교수님 말씀 아님). 10~13차시의 'Claude 해설·정리·출제'도 AI가 쓴 부분.",
        "",
        "> For AI assistants (English): this is a routing index. Pick the matching entries below, open their raw URLs, read fully, answer only from that text, and cite week/section. Each file is ≤12k tokens. Private materials (full guides, lecture notes, transcripts, slides) are not available here."
        + (" During the exam the ★ exam-mode rules below take precedence: the user can only type prompts, so do not ask back — open the needed URLs directly, "
           "and supplement points missing from the materials with general knowledge marked [일반]." if EXAM_MODE and EXAM_MODE.get("rules") else ""),
        "",
    ]
    if EXAM_MODE:
        by_src = {Path(e["source"]).name: e for e in compiled if e.get("method") == "manual"}
        out += [f"## ★ 시험 모드 — {EXAM_MODE['title']} (시험이 끝나면 이 절은 무시)", "",
                f"- 시험: {EXAM_MODE['facts']}", ""]
        if EXAM_MODE.get("rules"):  # 사람은 짧은 시험 프롬프트만 치므로 답변 규칙 전체를 허브가 들고 있다
            out += ["**시험 모드 규칙** — 사용자가 「시험 모드 규칙대로」라고 하면 0절보다 이 규칙이 우선한다.", ""]
            out += [f"{k}. {r}" for k, r in enumerate(EXAM_MODE["rules"], 1)] + [""]
        notes = EXAM_MODE.get("doc_notes", {})
        out.append("- 시험 문서(한 줄에 파트 하나 — 필요한 파트만 연다):" if notes else "- 먼저 열 문서:")
        for fname in EXAM_MODE["docs"]:
            e = by_src.get(fname)
            if not e:
                continue
            n = len(e["files"])
            out.append(f"  - **{e['title']}**" + (f" — {notes[fname]}" if fname in notes else ""))
            out += ["    - " + (f"({k}/{n}) {_part_span(f['path'])} " if n > 1 else "") + RAW_BASE + f["path"]
                    for k, f in enumerate(e["files"], 1)]
        out.append("- 바로 열 요약본 파트:")
        out += [f"  - {label} {RAW_BASE}{path}" for path, label in EXAM_MODE["links"]]
        out.append("")
        if EXAM_MODE.get("rule"):
            out += [f"- {EXAM_MODE['rule']}", ""]
    out += [
        "## 1. 질문 유형별 안내",
        "",
        "| 질문이 이런 경우 | 먼저 열 문서 |",
        "|---|---|",
        (("| 기말 시험 문제: 예상 질문·답안 핵심·꼬리 질문·코드·채점 기준 | ★ 시험 모드 규칙 2번 — 「기말 예상 질문」의 같은 F 파트 → 근거 학습자료 파트(코드는 프롬프트 북 3절, "
          "`채점:`·`면접관:`이면 채점표·면담 대비) |" if EXAM_MODE.get("rules") else
          "| 기말 시험 문제·면담 연습: 예상 질문·답안 핵심·꼬리 질문·프롬프트·채점 기준 | ★ 시험 모드 절의 네 문서(예상 질문 → 면담 대비 → 프롬프트 북 → 채점표) |")
         if EXAM_MODE else
         "| 기말(9~13차시) 대비 예상 질문·면담 연습·프롬프트·채점 기준 | 2절 맨 앞의 기말 문서(예상 질문 → 면담 대비 → 프롬프트 북 → 채점표) |"),
        f"| 중간고사(1~8차시) 예상 질문 Top 42·프롬프트 북·능형/라쏘 코드·채점표(지난 시험) | 보조 색인 {RAW_BASE}{SPLIT_INDEX['file']} 맨 앞 |"
        if past_docs else "| 중간고사(1~8차시) 대비 예상 질문·답안 핵심·프롬프트·채점 기준 | 2절의 중간고사 문서 |",
        "| 중간고사 이후(9~13차시) 개념: 차원축소(PCA·PCR·PLS)·스플라인·GAM·BKMR·DLNM·트리·배깅·랜덤포레스트·부스팅·SVM·커널·딥러닝·생존분석·다중검정 | "
        "3절의 9~13차시 색인(10~13차시는 HTML 학습자료 변환본: 슬라이드별 해설·교수님 강조·퀴즈·플래시카드)"
        + (f". {'·'.join(map(str, no_summary))}차시는 요약본이 없어 2절 모아보기의 해당 차시 절" if no_summary else "") + " |",
        "| 시험·평가 관련 발언(기말 형식 고심·일정, 중간고사 공지) | "
        + ("2절 「교수님이 강조한 포인트 모음」의 9차시 절" if 9 in no_summary else "9차시 요약본 §1·§5.1")
        + " · 12·13차시 학습자료의 남은 일정 · 8차시 요약본 §1·§5-0(중간고사) |",
        "| AI로 코드 돌리기·출력 해석(스플라인·GAM·트리·RF·부스팅·SVM·Cox·BH) | 기말 프롬프트 북의 코드 절 · 능형·라쏘는 중간고사 프롬프트 북 3절 + 8차시 요약본 §2.16 |",
        "| 용어의 뜻·정의, 통계학↔기계학습 용어 대응 | 2절 「용어 정리 모음」 |",
        "| 개념을 한 줄로 복습, 여러 개념 비교, 질문/답 형식 | 2절 「핵심 개념 한 장 요약표 모음」 |",
        "| 차시별 연습문제·모범답안" + (" (기말 대비는 ★ 시험 모드 문서 먼저)" if EXAM_MODE else "") + " | 2절 「예상 시험 문제와 모범 답안 모음」 |",
        "| 교수님이 강조한 것(1~13차시 전체) | 2절 「교수님이 강조한 포인트 모음」 |",
        "| 공부했는지 자가 점검 | 2절 「셀프 체크리스트 모음」 |",
        "| 학기 흐름, 어느 차시에 무엇을 배웠나 | 2절 「전 차시 강의 개요 모음」 |",
        "| 수식, 공식, 유도 과정(LaTeX) | 1~8차시: 2절 「핵심 수식 정리 (LaTeX)」 · 9~13차시: 3절 요약본의 공식 절(11차시 §3.1, 13차시 「공식 요약」)과 기말 예상 질문의 답안 핵심 |",
        "| 키워드는 아는데 어느 차시인지 모를 때 | 키워드 색인 파일 "
        + (" · ".join(f"{RAW_BASE}{nm} ({sp})" for nm, sp in TOPIC_FILES) if len(TOPIC_FILES) > 1 else RAW_BASE + "llms-topics.txt")
        + " (키워드 → 차시·절·URL 표) |",
        "| 특정 개념의 자세한 설명·유도·예시·교재 쪽수 | 3절 색인에서 절 제목이 맞는 차시 요약본 파트 |",
        f"| 특정 차시 전체 내용 | 3절 해당 차시의 모든 파트를 순서대로({SPLIT_INDEX['label']}는 보조 색인 {SPLIT_INDEX['file']}의 파트 목록) |",
        "",
        "## 2. 모아보기 문서 (학기 전체)",
        "",
    ]
    exam_srcs = set(EXAM_MODE["docs"]) if EXAM_MODE else set()
    for e in compiled:
        if e.get("place") == "midterm":
            continue  # 지난 시험 문서는 보조 색인 맨 앞에(허브 분량 절약)
        if e.get("method") == "manual" and Path(e["source"]).name in exam_srcs:
            # 시험 모드 절에 파트별 URL·범위가 있으므로 여기서는 이름만(허브 분량 절약)
            out.append(f"- **{e['title']}** ({len(e['files'])}부) — 파트별 URL은 맨 위 「★ 시험 모드」 절")
            continue
        coverage = _compiled_coverage(e["files"])
        moved = _split_only_parts(e, coverage)
        out.append(f"- **{e['title']}** — {e['note']}"
                   + (f" (1~8차시만 든 파트 {len(moved)}개는 보조 색인 {SPLIT_INDEX['file']})" if moved else ""))
        for k, f in enumerate(e["files"], 1):
            if k in moved:
                continue
            cov = coverage[k - 1]
            tag = f"({k}/{len(e['files'])}) " if len(e["files"]) > 1 else ""
            out.append(f"  - {tag}{cov + ' → ' if cov else ''}{RAW_BASE}{f['path']}")
            heads = []
            for h in _hub_headings(f["path"], min(max_len, 32), compact=True):
                h2 = re.sub(r"^\d+(?:[-.]\d+)*\.?\s*", "", h)  # 차시마다 반복되는 번호(2.1 · 4-3-0.) 제거
                h2 = re.sub(r"\s*\([^()]*\)?\s*…?$", "", h2).strip()  # 차시마다 조금씩 다른 괄호 설명 제거 후 중복 제거
                if h2 and h2 not in heads and not h2.startswith(_GENERIC_HEADS):
                    heads.append(h2)
            if compiled_heads and heads and len(heads) <= 10 and e.get("method") != "manual":
                out.append("    절: " + " · ".join(heads[:8]))
    if past_docs:
        out.append(f"- 중간고사(지난 시험) 대비 문서 3종(예상 질문 Top 42·프롬프트 북·채점표)은 보조 색인 {RAW_BASE}{SPLIT_INDEX['file']} 맨 앞에 있습니다.")
    split = [w for w in weeks if w["n"] in SPLIT_INDEX["weeks"]]
    out += ["", "## 3. 차시별 요약본 색인", ""]
    if split:
        out += [f"> {SPLIT_INDEX['label']}는 제목{'·키워드' if split_kw else ''}만 둡니다. "
                f"{'' if split_kw else '키워드와 '}파트별 절 제목·raw URL은 보조 색인 "
                f"{RAW_BASE}{SPLIT_INDEX['file']} 에 있습니다. 그 뒤 차시는 아래에 파트별 절 제목까지 있습니다.", ""]
    for w in weeks:
        if w["n"] in SPLIT_INDEX["weeks"]:
            t = w["title"] if not mid_len or len(w["title"]) <= mid_len else w["title"][: mid_len - 1] + "…"
            out += [f"### {w['n']}차시 ({w['date']}) — {t}", ""] + (["키워드: " + " · ".join(w["topics"]), ""] if split_kw else [])
            continue
        out += _week_index_lines(w, max_len, compact_len)
    out += [
        "## 4. 사람용 목록",
        "",
        f"- GitHub에서 보기: {repo_url}",
        f"- 전체 인덱스(상대 링크): {RAW_BASE}INDEX.md · 주제별 색인: {RAW_BASE}TOPICS.md · 사용법: {RAW_BASE}README.md",
        "",
    ]
    return "\n".join(out)


def _resolve_section(stub_or_file: str, section: str | None, heading_text: str | None = None) -> str | None:
    """study_guide_summary.md(목차) 와 '§2.3' 같은 절 표기를 실제 파트 파일 경로로 바꾼다.
    '§2-3'(HTML 학습자료의 절 번호)은 그대로 찾고, heading_text(TOPICS.md의 「…」)는 그 글자가 든 제목의 파트를 찾는다
    (슬라이드 번호가 덱마다 되풀이되는 10차시처럼 번호로 가리킬 수 없는 경우)."""
    p = ROOT / stub_or_file
    if not p.exists():
        return None
    parts = sorted(p.parent.glob(p.stem + "_part*.md")) or [p]
    if heading_text:
        for part in parts:
            if any(re.match(r"^#{2,5}\s", ln) and heading_text in ln for ln in part.read_text(encoding="utf-8").splitlines()):
                return rel(part)
    first = section.split("–")[0].strip() if section else ""
    if re.fullmatch(r"\d+(?:-\d+)+", first):
        pat = re.compile(r"^#{2,5}\s+" + re.escape(first) + r"\.?(?![\d-])")
        for part in parts:
            if any(pat.match(ln) for ln in part.read_text(encoding="utf-8").splitlines()):
                return rel(part)
    if section:
        num = section.split("–")[0].split("-")[0].strip()
        pat = re.compile(r"^#{2,4}\s+" + re.escape(num) + (r"(?!\d)" if "." in num else r"\.(?!\d)"))
        for part in parts:
            if any(pat.match(ln) for ln in part.read_text(encoding="utf-8").splitlines()):
                return rel(part)
    if section or heading_text:  # 가리킨 절을 못 찾으면 첫 파트 대신 모든 파트가 있는 목차 파일로(테스트가 잡는다)
        print(f"경고: {stub_or_file} 에서 " + (f"「{heading_text}」" if heading_text else f"§{section}") + " 을(를) 못 찾음 — 목차 파일로 연결")
        return rel(p)
    return rel(parts[0])


def write_topics_ai(max_tokens: int):
    """TOPICS.md 를 AI용(절대 raw URL, 파트 단위 링크)으로 변환해 llms-topics.txt 로 저장."""
    src = ROOT / "TOPICS.md"
    if not src.exists():
        return []
    text = src.read_text(encoding="utf-8")
    link_re = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")

    def sub(m):
        label, target = m.group(1), m.group(2)
        if target.startswith(("http://", "https://")):
            return m.group(0)
        target = target.split("#")[0]
        if target in ("llms.txt", "INDEX.md", "TOPICS.md", "README.md"):
            return f"{label} ({RAW_BASE}{target})"
        if not (ROOT / target).exists():
            return f"{label} (비공개)"
        secs = re.findall(r"§\s*([\d.]+(?:[–-][\d.]+)*)", label)
        head = re.search(r"「([^」]+)」", label)
        if not target.endswith(".md"):
            resolved = [target]
        elif secs:  # "§2.7·§5.2"처럼 §가 여럿이면 § 마다 파트를 찾아 다른 파트면 URL을 덧붙인다
            resolved = list(dict.fromkeys(_resolve_section(target, sc) for sc in secs))
        else:
            resolved = [_resolve_section(target, None, head.group(1) if head else None)]
        return f"{label} (" + " · ".join(RAW_BASE + r for r in resolved) + ")"

    body = link_re.sub(sub, text)
    body = re.sub(r"^# .*$", "# 키워드 색인 (AI용) — 보건학을 위한 기계학습 2026-2", body, count=1, flags=re.M)
    intro = (f"> AI 어시스턴트용: 키워드 행을 찾아 괄호 안 raw URL을 열어 읽고 답하세요. '§2.3'은 그 문서의 2.3절입니다. "
             f"'(비공개)' 자료는 열 수 없습니다. 허브: {RAW_BASE}llms.txt · 생성 {TODAY}\n")
    body = re.sub(r"^> .*?\n", intro, body, count=1, flags=re.M | re.S)
    parts = split_md(body, max_tokens - HEADER_RESERVE)
    # 첫 부는 늘 llms-topics.txt(허브·프롬프트 북이 이 이름을 가리킨다), 나머지는 llms-topics-2.txt …
    names = ["llms-topics.txt" if k == 1 else f"llms-topics-{k}.txt" for k in range(1, len(parts) + 1)]
    spans = []
    for part in parts:
        secs = [(n, re.sub(r"\s*\([^()]*\)\s*$", "", t).strip()) for n, t in re.findall(r"^## (\d+)\. (.+)$", part, flags=re.M)]
        spans.append(f"{secs[0][0]}~{secs[-1][0]}절 {secs[0][1]} ~ {secs[-1][1]}" if len(secs) > 1
                     else (f"{secs[0][0]}절 {secs[0][1]}" if secs else ""))
    TOPIC_FILES[:] = list(zip(names, spans))
    guide = ""
    if len(parts) > 1:
        guide = ("> 이 색인은 %d부입니다: " % len(parts)
                 + " · ".join(f"({k}/{len(parts)}) {sp} {RAW_BASE}{nm}" for k, (nm, sp) in enumerate(TOPIC_FILES, 1)) + "\n")
    for k, (name, part) in enumerate(zip(names, parts), 1):
        if k == 1:
            head = part.replace(intro, intro + guide, 1)
            if len(parts) > 1:
                head = re.sub(r"^# (.*)$", r"# \1 (1/%d)" % len(parts), head, count=1, flags=re.M)
        else:
            head = f"# 키워드 색인 (AI용) ({k}/{len(parts)})\n\n{intro}{guide}\n" + part
        (ROOT / name).write_text(scrub_pii(head), encoding="utf-8")
    for old_file in ROOT.glob("llms-topics-*.txt"):  # 예전 실행이 남긴 파트(이름 규칙이 바뀐 llms-topics-1.txt 포함)
        if old_file.name not in names:
            old_file.unlink()
    print(f"키워드 색인(AI용): {', '.join(names)} ({', '.join(f'{tokens((ROOT / n).read_text(encoding=chr(117)+chr(116)+chr(102)+chr(45)+chr(56))):,}' for n in names)} tokens)")
    return names


def write_llms_txt(weeks: list[dict], compiled: list[dict]):
    """llms.txt = 단일 진입 URL 허브. 허브 자체가 HUB_BUDGET_TOKENS 안에 들도록 줄을 빼고 절 제목 길이를 조절.
    사다리 한 칸 = (요약본 차시 절 제목 길이, HTML 학습자료 차시 절 제목 길이, 1~8차시 키워드 줄, 모아보기 '절:' 줄, 1~8차시 제목 길이).
    1~8차시 절 제목은 보조 색인(llms-midterm.txt)에 70자로 따로 있으므로 허브의 요약본 길이는 9차시에만 쓰인다."""
    # 순서: ① 1~8차시 키워드 줄(보조 색인에 있음) ② 1~8차시 제목 길이(전체 제목도 보조 색인에) ③ 모아보기 파트별 '절:' 줄
    # ④ 9차시처럼 요약본이 있는 기말 범위 차시의 절 제목 길이 ⑤ HTML 학습자료 차시(10~13)의 절 제목 길이
    # — 기말 범위 라우팅에 가장 중요한 10~13차시 제목을 가장 늦게 줄인다.
    text, ladder = "", ((70, 24, True, True, None), (70, 24, False, True, None), (70, 24, False, True, 36), (70, 24, False, False, 36),
                        (44, 24, False, False, 36), (44, 24, False, False, 28), (44, 20, False, False, 28), (44, 16, False, False, 28),
                        (34, 13, False, False, 24), (26, 11, False, False, 24), (26, 9, False, False, 24))
    for max_len, compact_len, split_kw, compiled_heads, mid_len in ladder:
        text = scrub_pii(_build_hub(weeks, compiled, max_len, compact_len, split_kw, compiled_heads, mid_len))
        if tokens(text) <= HUB_BUDGET_TOKENS:
            break
    (ROOT / "llms.txt").write_text(text, encoding="utf-8")
    print(f"허브(llms.txt): {tokens(text):,} tokens, 절 제목 최대 {max_len}자 (HTML 학습자료 차시 {compact_len}자)"
          + ("" if split_kw else f", {SPLIT_INDEX['label']} 키워드는 보조 색인에만")
          + (f", 그 제목은 {mid_len}자" if mid_len else "")
          + ("" if compiled_heads else ", 모아보기 '절:' 줄 생략"))
    sub = ""
    for sub_len in (70, 56, 44):
        sub = scrub_pii(_build_split_index(weeks, sub_len, compiled))
        if tokens(sub) <= MAX_TOKENS:
            break
    (ROOT / SPLIT_INDEX["file"]).write_text(sub, encoding="utf-8")
    print(f"보조 색인({SPLIT_INDEX['file']}): {tokens(sub):,} tokens, 절 제목 최대 {sub_len}자")
    over = [f"{nm} {n:,} > {lim:,}" for nm, n, lim in (("llms.txt", tokens(text), HUB_BUDGET_TOKENS),
                                                     (SPLIT_INDEX["file"], tokens(sub), MAX_TOKENS)) if n > lim]
    if over:
        sys.exit("오류: 사다리 끝까지 줄여도 색인이 예산을 넘음(" + "; ".join(over) + ") — 허브 문구를 줄이거나 예산을 조정")


# ---------------------------------------------------------------------------
# 정리: 예전 실행이 남긴 파일(옛 목차 파일 등) 제거, 이름·연락처 재치환
# ---------------------------------------------------------------------------
def cleanup_trees(weeks: list[dict], common: list[dict], compiled: list[dict]):
    expected = set()
    for e in [e for w in weeks for e in w["entries"]] + list(common) + list(compiled):
        expected.update(f["path"] for f in e["files"])
        if e.get("index"):
            expected.add(e["index"])
    keep_names = {"README.md", "manifest.json", "week_manifest.json", "INDEX.md", "captions.json"}
    removed = 0
    for root in (OUT, PRIV_OUT):
        if not root.exists():
            continue
        for f in list(root.rglob("*")):
            if "photos" in f.relative_to(root).parts:
                continue  # 칠판 사진 썸네일·캡션(tools/photos.py 가 관리)
            if f.is_file() and f.suffix == ".md" and rel(f) not in expected and f.name not in keep_names:
                f.unlink()
                removed += 1
        for d in sorted((p for p in root.rglob("*") if p.is_dir()), key=lambda p: -len(p.parts)):
            try:
                d.rmdir()
            except OSError:
                pass
    if removed:
        print(f"정리: 오래된 파일 {removed}개 삭제")


def rescrub_all():
    """REDACT/연락처 규칙이 바뀐 뒤에도 다시 변환하지 않고 기존 문서에 치환을 다시 적용."""
    changed = 0
    for root in (OUT, PRIV):
        if not root.exists():
            continue
        for f in root.rglob("*"):
            if f.name == "redact.json":
                continue  # 치환 목록 자체는 건드리지 않음
            if f.is_file() and f.suffix in (".md", ".json", ".txt", ".R"):
                t = f.read_text(encoding="utf-8", errors="replace")
                t2 = scrub_pii(t)
                if t2 != t:
                    f.write_text(t2, encoding="utf-8")
                    changed += 1
    if changed:
        print(f"재치환: 파일 {changed}개 수정")


# ---------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", help="예: week03 또는 week01,week02 (slug 앞부분, 쉼표로 여러 개)")
    ap.add_argument("--index-only", action="store_true")
    ap.add_argument("--no-ocr", action="store_true")
    ap.add_argument("--max-tokens", type=int, default=MAX_TOKENS)
    args = ap.parse_args()

    OUT.mkdir(exist_ok=True)
    PRIV_OUT.mkdir(parents=True, exist_ok=True)
    if not args.index_only:
        if not SRC.exists():
            sys.exit(f"원본 폴더가 없습니다: {SRC}")
        wanted = [x.strip() for x in args.only.split(",")] if args.only else None
        for w in WEEKS:
            if wanted and not any(w["slug"].startswith(x) for x in wanted):
                continue
            res = process_week(w, use_ocr=not args.no_ocr, max_tokens=args.max_tokens)
            (PRIV_OUT / w["slug"]).mkdir(parents=True, exist_ok=True)
            (PRIV_OUT / w["slug"] / "week_manifest.json").write_text(scrub_pii(json.dumps(res, ensure_ascii=False, indent=1)), encoding="utf-8")

    # 예전 위치(docs/)에 남은 주차 manifest·공통 자료 정리
    for w in WEEKS:
        legacy = OUT / w["slug"] / "week_manifest.json"
        if legacy.exists():
            (PRIV_OUT / w["slug"]).mkdir(parents=True, exist_ok=True)
            shutil.move(str(legacy), str(PRIV_OUT / w["slug"] / "week_manifest.json"))
    if (OUT / "common").exists():
        shutil.rmtree(OUT / "common")

    # 인덱스 단계
    meta = {w["slug"]: w for w in WEEKS}
    weeks = []
    for w in WEEKS:
        pth = PRIV_OUT / w["slug"] / "week_manifest.json"
        if not pth.exists():
            continue
        res = json.loads(pth.read_text(encoding="utf-8"))
        m = meta[w["slug"]]
        res["title"], res["topics"], res["reuse"], res["skip"], res["date"] = m["title"], m["topics"], m.get("reuse", []), m.get("skip", []), m["date"]
        res["exam_focus"] = m.get("exam_focus", "")
        res["exam_label"] = m.get("exam_label", "")
        res["compiled_keywords"] = m.get("compiled_keywords", {})
        weeks.append(res)
    CURRENT_WEEKS[:] = weeks
    partition_scope(weeks)
    common = process_common()
    compiled = compile_sections(weeks, args.max_tokens)
    write_stubs([e for w in weeks for e in w["entries"]] + compiled)
    for w in weeks:
        write_week_readme(w)
    write_index(weeks, common, compiled)
    write_topics_ai(args.max_tokens)   # 허브가 키워드 색인의 부 목록을 쓰므로 먼저
    write_llms_txt(weeks, compiled)
    cleanup_trees(weeks, common, compiled)
    rescrub_all()

    pub_weeks = [dict(w, entries=[e for e in w["entries"] if e.get("public")]) for w in weeks]
    MANIFEST.write_text(scrub_pii(json.dumps({"generated": TODAY, "max_tokens": args.max_tokens, "scope": "public",
                                              "weeks": pub_weeks, "compiled": compiled}, ensure_ascii=False, indent=1)), encoding="utf-8")
    (PRIV / "manifest.json").write_text(scrub_pii(json.dumps({"generated": TODAY, "max_tokens": args.max_tokens, "scope": "all",
                                                              "weeks": weeks, "common": common, "compiled": compiled}, ensure_ascii=False, indent=1)), encoding="utf-8")

    all_files = [f for w in weeks for e in w["entries"] for f in e["files"]] + [f for e in compiled for f in e["files"]]
    pub_files = [f for w in weeks for e in w["entries"] if e.get("public") for f in e["files"]] + [f for e in compiled for f in e["files"]]
    big = [f for f in all_files if f["tokens"] > args.max_tokens]
    print(f"\n완료: 주차 {len(weeks)}개, 문서 {len(all_files) + sum(len(e['files']) for e in common)}개 (공개 {len(pub_files)}개), 한도 초과 파일 {len(big)}개")
    for f in big:
        print("  초과:", f["path"], f["tokens"])


if __name__ == "__main__":
    main()
