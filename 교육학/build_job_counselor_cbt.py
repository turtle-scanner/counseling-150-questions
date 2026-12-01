# -*- coding: utf-8 -*-
import json, re, subprocess, shutil, os

# 직업상담사 2급 필기 5과목 × 10문항 = 총 50문항 (역대 빈출 핵심 기출 기반)
QUESTIONS = [
    # ==================== 1과목: 직업상담학 (1~10) ====================
    {
        "id": 1, "subj": 1, "subj_name": "직업상담학",
        "q": "윌리엄슨(E. Williamson)의 특성-요인 직업상담에서 제시한 상담 과정 6단계의 순서로 옳은 것은?",
        "opts": [
            "분석 → 종합 → 진단 → 예후(예측) → 상담 → 추수지도",
            "진단 → 분석 → 종합 → 상담 → 예후(예측) → 추수지도",
            "분석 → 진단 → 종합 → 예후(예측) → 상담 → 추수지도",
            "종합 → 분석 → 진단 → 상담 → 예후(예측) → 추수지도"
        ],
        "ans": 0,
        "exp": "윌리엄슨 특성-요인 상담 6단계: ① 분석(자료수집) → ② 종합(요약·조직) → ③ 진단(원인규명) → ④ 예후(예측) → ⑤ 상담(치료) → ⑥ 추수지도(사후관리)."
    },
    {
        "id": 2, "subj": 1, "subj_name": "직업상담학",
        "q": "보딘(E. Bordin)의 정신역동적 직업상담에서 제시한 내담자의 진로 문제 원인 5가지에 해당하지 않는 것은?",
        "opts": [
            "의존성",
            "정보의 부족",
            "내적 갈등",
            "비합리적 신념의 고착"
        ],
        "ans": 3,
        "exp": "보딘의 5가지 진로 문제 원인: ① 의존성, ② 정보의 부족, ③ 내적 갈등, ④ 직업선택에 대한 불안, ⑤ 확신의 결여. '비합리적 신념'은 엘리스(REBT)의 개념입니다."
    },
    {
        "id": 3, "subj": 1, "subj_name": "직업상담학",
        "q": "로저스(C. Rogers)의 내담자중심 직업상담에서 상담자가 갖추어야 할 3가지 핵심 태도로 옳게 짝지어진 것은?",
        "opts": [
            "일치성(진실성), 무조건적 긍정적 존중, 공감적 이해",
            "직면, 해석, 전이 분석",
            "논리적 논박, 실증적 논박, 실용적 논박",
            "모델링, 강화, 체계적 둔감화"
        ],
        "ans": 0,
        "exp": "로저스의 상담자 3대 핵심 조건: ① 일치성(진실성), ② 무조건적 긍정적 존중(수용), ③ 공감적 이해."
    },
    {
        "id": 4, "subj": 1, "subj_name": "직업상담학",
        "q": "크라이티스(J. Crites)의 포괄적 직업상담에서 제시한 상담의 3단계 순서로 옳은 것은?",
        "opts": [
            "진단 → 명료화 또는 해석 → 문제해결",
            "탐색 → 전환 → 행동",
            "관계형성 → 목표설정 → 종결",
            "분석 → 종합 → 추수지도"
        ],
        "ans": 0,
        "exp": "크라이티스의 포괄적 직업상담 3단계: ① 진단(흥미·적성·성격 불일치 파악) → ② 명료화 또는 해석(태도·행동 규명) → ③ 문제해결(대안 탐색 및 의사결정)."
    },
    {
        "id": 5, "subj": 1, "subj_name": "직업상담학",
        "q": "생애진로사정(LCA: Life Career Assessment)의 4가지 구성 영역에 해당하지 않는 것은?",
        "opts": [
            "진로사정",
            "전형적인 하루",
            "강점과 장애",
            "표준화 지능검사 실시"
        ],
        "ans": 3,
        "exp": "생애진로사정(LCA)은 구조화된 초기 면담 기법으로 ① 진로사정, ② 전형적인 하루, ③ 강점과 장애, ④ 요약의 4단계로 구성됩니다."
    },
    {
        "id": 6, "subj": 1, "subj_name": "직업상담학",
        "q": "상담자가 내담자의 말과 행동, 또는 말과 말 사이의 모순이나 불일치를 지적하여 내담자가 스스로 자각하도록 돕는 상담 기법은?",
        "opts": [
            "직면(Confrontation)",
            "재진술(Paraphrasing)",
            "감정 반영(Reflection of feeling)",
            "자기개방(Self-disclosure)"
        ],
        "ans": 0,
        "exp": "직면(Confrontation)은 내담자의 언어적·비언어적 표현 간의 불일치나 모순을 지적하여 현실을 직시하도록 돕는 기법입니다."
    },
    {
        "id": 7, "subj": 1, "subj_name": "직업상담학",
        "q": "행동주의 직업상담에서 불안을 유발하는 자극을 약한 것부터 강한 것 순으로 위계표를 작성하고, 이완된 상태에서 점진적으로 불안을 제거하는 기법은?",
        "opts": [
            "체계적 둔감법",
            "홍수법(범람법)",
            "혐오치료",
            "토큰경제"
        ],
        "ans": 0,
        "exp": "울페(Wolpe)의 체계적 둔감법은 상호제지 원리에 기반하여 ① 근육이완훈련 → ② 불안 위계표 작성 → ③ 둔감화의 3단계로 진행됩니다."
    },
    {
        "id": 8, "subj": 1, "subj_name": "직업상담학",
        "q": "엘리스(A. Ellis)의 합리적 정서행동치료(REBT)에서 ABCDEF 모델의 'D'가 의미하는 것은?",
        "opts": [
            "비합리적 신념에 대한 논박(Dispute)",
            "선행사건(Activating event)",
            "신념체계(Belief system)",
            "정서적·행동적 결과(Consequence)"
        ],
        "ans": 0,
        "exp": "REBT ABCDEF 모델: A(선행사건) - B(신념) - C(결과) - D(논박: 실증·논리·실용적) - E(효과) - F(새로운 감정)."
    },
    {
        "id": 9, "subj": 1, "subj_name": "직업상담학",
        "q": "집단 직업상담의 장점에 대한 설명으로 가장 거리가 먼 것은?",
        "opts": [
            "시간과 비용 면에서 경제적이고 효율적이다.",
            "비슷한 고민을 가진 구성원 간 보편성과 지지를 경험할 수 있다.",
            "개인상담에 비해 내담자 개개인의 비밀보장이 훨씬 완벽하게 유지된다.",
            "타인의 피드백을 통해 대인관계 및 면접 기술을 연습할 수 있다."
        ],
        "ans": 2,
        "exp": "집단상담은 다수의 집단원이 참여하므로 개인상담에 비해 '비밀보장'을 완벽하게 통제하기 어렵다는 단점이 있습니다."
    },
    {
        "id": 10, "subj": 1, "subj_name": "직업상담학",
        "q": "직업상담사의 윤리 강령 중 비밀보장의 원칙에 대한 예외 상황에 해당하지 않는 것은?",
        "opts": [
            "내담자가 자살이나 타해 등 심각한 위해를 가할 명백한 위험이 있는 경우",
            "법원의 정당한 명령에 의해 정보 제출이 요구되는 경우",
            "아동학대 등 법적으로 신고 의무가 규정된 경우",
            "내담자의 부모나 배우자가 단순히 상담 내용을 궁금해하여 요청하는 경우"
        ],
        "ans": 3,
        "exp": "가족의 단순한 궁금증이나 요청만으로는 비밀보장의 예외가 될 수 없으며, 내담자의 동의 없이 상담 내용을 공개해서는 안 됩니다."
    },

    # ==================== 2과목: 직업심리학 (11~20) ====================
    {
        "id": 11, "subj": 2, "subj_name": "직업심리학",
        "q": "홀랜드(J. Holland)의 육각형 모델에서 개인의 성격 유형과 직업 환경 유형이 서로 얼마나 잘 부합하는지를 나타내는 개념은?",
        "opts": [
            "일치성(Congruence)",
            "일관성(Consistency)",
            "변별성(Differentiation)",
            "정체성(Identity)"
        ],
        "ans": 0,
        "exp": "일치성(개인↔환경 부합), 일관성(육각형 인접 정도), 변별성(유형 간 점수 차이), 정체성(목표·흥미의 명확성)."
    },
    {
        "id": 12, "subj": 2, "subj_name": "직업심리학",
        "q": "수퍼(D. Super)의 생애진로발달단계 중 25~44세에 해당하며 '안정화 → 공고화 → 진전(발전)'의 하위 단계를 거치는 시기는?",
        "opts": [
            "성장기",
            "탐색기",
            "확립기",
            "유지기"
        ],
        "ans": 2,
        "exp": "수퍼의 5단계: 성장기(0~14) → 탐색기(15~24) → 확립기(25~44: 안정화·공고화·진전) → 유지기(45~64) → 쇠퇴기(65세 이상)."
    },
    {
        "id": 13, "subj": 2, "subj_name": "직업심리학",
        "q": "갓프레드슨(L. Gottfredson)의 제한-타협 이론에서 현실적 장벽으로 인해 진로 타협이 불가피할 때, 개인이 가장 먼저 포기하는 요소와 끝까지 지키려는 요소로 옳게 짝지어진 것은?",
        "opts": [
            "가장 먼저 포기: 흥미 / 끝까지 유지: 성역할",
            "가장 먼저 포기: 성역할 / 끝까지 유지: 흥미",
            "가장 먼저 포기: 사회적 지위 / 끝까지 유지: 흥미",
            "가장 먼저 포기: 성역할 / 끝까지 유지: 사회적 지위"
        ],
        "ans": 0,
        "exp": "타협 순서(최근에 발달한 것부터 포기): ① 흥미(가장 먼저 포기) → ② 사회적 지위(명성) → ③ 성역할(가장 끝까지 유지)."
    },
    {
        "id": 14, "subj": 2, "subj_name": "직업심리학",
        "q": "크롬볼츠(J. Krumboltz)의 계획된 우연 이론에서 예기치 못한 사건을 진로 기회로 전환하기 위해 필요한 5가지 기술에 해당하지 않는 것은?",
        "opts": [
            "호기심",
            "인내심",
            "융통성",
            "완벽주의"
        ],
        "ans": 3,
        "exp": "계획된 우연 5대 기술: ① 호기심, ② 인내심, ③ 융통성, ④ 낙관성, ⑤ 위험감수."
    },
    {
        "id": 15, "subj": 2, "subj_name": "직업심리학",
        "q": "다위스(R. Dawis)와 로프퀴스트(L. Lofquist)의 직업적응이론(TWA)에서 개인의 욕구가 작업환경의 강화요인에 의해 충족되는 정도를 의미하는 개념은?",
        "opts": [
            "만족(Satisfaction)",
            "만족성(Satisfactoriness)",
            "끈기(Perseverance)",
            "반응성(Reactiveness)"
        ],
        "ans": 0,
        "exp": "만족(Satisfaction)은 개인이 환경에 대해 느끼는 만족(욕구↔강화), 만족성(Satisfactoriness)은 조직이 개인의 직무수행에 대해 느끼는 만족(능력↔직무요구)입니다."
    },
    {
        "id": 16, "subj": 2, "subj_name": "직업심리학",
        "q": "로우(A. Roe)의 욕구이론에서 따뜻하고 수용적인 부모-자녀 관계에서 성장한 사람이 선택하는 경향이 높은 직업군은?",
        "opts": [
            "인간 지향(사람 지향) 직업군",
            "비인간 지향(사물·기술 지향) 직업군",
            "과학·자연 지향 직업군",
            "야외 활동 지향 직업군"
        ],
        "ans": 0,
        "exp": "로우는 따뜻한 가정환경(과보호·수용)에서 자란 사람은 서비스·교육·문화 등 '인간 지향 직업군'을, 차가운 환경(거부·회피)은 '비인간 지향 직업군'을 선택한다고 보았습니다."
    },
    {
        "id": 17, "subj": 2, "subj_name": "직업심리학",
        "q": "심리검사의 신뢰도 추정 방법 중 동일한 검사를 일정 시간 간격을 두고 같은 대상에게 두 번 실시하여 상관계수를 구하는 방법은?",
        "opts": [
            "검사-재검사 신뢰도",
            "동형검사 신뢰도",
            "반분 신뢰도",
            "내적 합치도(크론바흐 알파)"
        ],
        "ans": 0,
        "exp": "검사-재검사 신뢰도는 시간적 안정성을 측정하며, 이월효과(기억·연습효과)가 단점으로 작용할 수 있습니다."
    },
    {
        "id": 18, "subj": 2, "subj_name": "직업심리학",
        "q": "심리검사의 타당도 중 검사 점수가 장래의 직무 수행이나 학업 성취를 얼마나 정확히 예측하는지를 나타내는 타당도는?",
        "opts": [
            "예언 타당도",
            "내용 타당도",
            "공인(동시) 타당도",
            "안면 타당도"
        ],
        "ans": 0,
        "exp": "준거관련 타당도는 측정 시점에 따라 현재 준거와 비교하는 '공인 타당도'와 미래 준거를 예측하는 '예언 타당도'로 나뉩니다."
    },
    {
        "id": 19, "subj": 2, "subj_name": "직업심리학",
        "q": "맥코믹(McCormick) 등이 개발한 직무분석 기법으로, 직무를 6개 영역 194개 항목으로 구조화하여 계량적 분석이 가능한 기법은?",
        "opts": [
            "직위분석질문지(PAQ)",
            "기능적 직무분석(FJA)",
            "결정적 사건기법(CIT)",
            "과업목록법(TI)"
        ],
        "ans": 0,
        "exp": "직위분석질문지(PAQ)는 작업자 중심의 구조화된 직무분석 기법(정보입력·정신과정·작업산출·대인관계·작업환경·기타 6개 영역)입니다."
    },
    {
        "id": 20, "subj": 2, "subj_name": "직업심리학",
        "q": "카라섹(Karasek)의 직무요구-통제 모형에서 직무 스트레스가 가장 높게 나타나는 '고긴장(High-strain) 직무'의 조건은?",
        "opts": [
            "직무 요구는 높고, 직무 통제(재량권)는 낮을 때",
            "직무 요구는 높고, 직무 통제(재량권)도 높을 때",
            "직무 요구는 낮고, 직무 통제(재량권)는 높을 때",
            "직무 요구는 낮고, 직무 통제(재량권)도 낮을 때"
        ],
        "ans": 0,
        "exp": "요구 높음 + 통제 낮음 = 고긴장 직무(스트레스 최고) / 요구 높음 + 통제 높음 = 능동적 직무(학습·동기 높음)."
    },

    # ==================== 3과목: 직업정보론 (21~30) ====================
    {
        "id": 21, "subj": 3, "subj_name": "직업정보론",
        "q": "한국표준직업분류(KSCO)에서 '직업'으로 인정받기 위한 4가지 요건에 해당하지 않는 것은?",
        "opts": [
            "계속성",
            "경제성",
            "윤리성 및 사회성",
            "고정된 정규직 고용 형태"
        ],
        "ans": 3,
        "exp": "한국표준직업분류상 직업의 요건: ① 계속성, ② 경제성(대가), ③ 윤리성(반사회적 활동 제외), ④ 사회성(속박 없는 자유로운 활동). 고용 형태(정규직 여부)는 무관합니다."
    },
    {
        "id": 22, "subj": 3, "subj_name": "직업정보론",
        "q": "한국표준직업분류(KSCO)에서 한 사람이 두 가지 이상의 서로 다른 직무를 수행할 때 분류하는 '다수직업 종사자 분류 원칙'의 우선순위로 옳은 것은?",
        "opts": [
            "취업시간 우선 → 수입 우선 → 조사 시 최근 직업 우선",
            "수입 우선 → 취업시간 우선 → 조사 시 최근 직업 우선",
            "학력 우선 → 취업시간 우선 → 수입 우선",
            "조사 시 최근 직업 우선 → 수입 우선 → 취업시간 우선"
        ],
        "ans": 0,
        "exp": "다수직업 종사자 분류 원칙 순서: ① 취업시간 우선의 원칙 → ② 수입 우선의 원칙 → ③ 조사 시 최근의 직업 원칙."
    },
    {
        "id": 23, "subj": 3, "subj_name": "직업정보론",
        "q": "한국표준직업분류(KSCO)의 10개 대분류 중 직무능력 수준이 가장 높은 '제4직능수준'에 주로 해당하는 대분류는?",
        "opts": [
            "관리자 및 전문가 및 관련 종사자",
            "사무 종사자",
            "서비스 및 판매 종사자",
            "단순노무 종사자"
        ],
        "ans": 0,
        "exp": "직능수준: 단순노무(1수준) / 사무·서비스·판매·농림어업·기능·기계조작(2수준) / 일부 전문가·준전문가(3수준) / 관리자·전문가(4수준)."
    },
    {
        "id": 24, "subj": 3, "subj_name": "직업정보론",
        "q": "한국표준산업분류(KSIC)에서 복합적인 산업활동을 수행하는 사업체의 주된 산업활동을 결정하는 가장 기본적인 기준은?",
        "opts": [
            "산출물(재화·서비스)에 대한 부가가치(측정 곤란 시 산출액)",
            "종사자 수의 비율",
            "사업체 대표자의 전공 분야",
            "사업체 건물의 면적 비율"
        ],
        "ans": 0,
        "exp": "한국표준산업분류의 주된 산업활동 결정 기준은 '부가가치'가 가장 큰 활동이며, 부가가치 측정이 어려울 경우 '산출액(매출액)'을 차선으로 사용합니다."
    },
    {
        "id": 25, "subj": 3, "subj_name": "직업정보론",
        "q": "한국직업사전의 부가직업정보 중 '직무기능(DPT)'의 3가지 영역으로 옳게 짝지어진 것은?",
        "opts": [
            "자료(Data) - 사람(People) - 사물(Things)",
            "설계(Design) - 계획(Plan) - 기술(Tech)",
            "수요(Demand) - 가격(Price) - 시간(Time)",
            "진단(Diagnosis) - 과정(Process) - 훈련(Training)"
        ],
        "ans": 0,
        "exp": "한국직업사전 직무기능은 자료(D), 사람(P), 사물(T) 3가지 영역으로 구분하여 직무의 복잡성을 나타냅니다."
    },
    {
        "id": 26, "subj": 3, "subj_name": "직업정보론",
        "q": "한국직업사전의 부가직업정보 중 '작업강도' 5단계에서 최고 20kg의 물건을 들어 올리고, 10kg 정도의 물건을 빈번히 들어 올리는 수준에 해당하는 것은?",
        "opts": [
            "아주 가벼운 작업",
            "가벼운 작업",
            "보통 작업",
            "힘든 작업"
        ],
        "ans": 2,
        "exp": "작업강도 5단계(최고 무게): 아주 가벼운(4kg) → 가벼운(8kg) → 보통(20kg) → 힘든(40kg) → 아주 힘든(40kg 이상)."
    },
    {
        "id": 27, "subj": 3, "subj_name": "직업정보론",
        "q": "국가기술자격법상 기술·기능 분야 국가기술자격의 5개 등급 체계로 옳은 것은?",
        "opts": [
            "기술사 - 기능장 - 기사 - 산업기사 - 기능사",
            "기술사 - 기사 - 기능장 - 산업기사 - 기능사",
            "기능장 - 기술사 - 기사 - 기능사 - 산업기사",
            "박사 - 기술사 - 기사 - 산업기사 - 기능사"
        ],
        "ans": 0,
        "exp": "기술·기능 분야 5등급: 기술사 → 기능장 → 기사 → 산업기사 → 기능사. (서비스 분야는 1급·2급·3급 또는 단일등급)"
    },
    {
        "id": 28, "subj": 3, "subj_name": "직업정보론",
        "q": "공공 직업정보와 비교한 민간 직업정보의 특성으로 옳은 것은?",
        "opts": [
            "대부분 무료로 제공되며 공익적 목적이 강하다.",
            "특정 대상이나 최신 채용 트렌드에 맞춘 신속하고 탄력적인 정보 제공이 가능하다.",
            "표준화된 기준에 따라 전국적·장기적 통계를 일관되게 생산한다.",
            "지속적인 조사와 업데이트가 법적으로 의무화되어 있다."
        ],
        "ans": 1,
        "exp": "민간 직업정보는 유료인 경우가 많고 객관성·지속성은 공공보다 낮을 수 있으나, 시장 변화에 맞춘 신속성·탄력성이 뛰어납니다."
    },
    {
        "id": 29, "subj": 3, "subj_name": "직업정보론",
        "q": "고용노동부와 한국고용정보원이 운영하는 통합 고용서비스 플랫폼으로, 구인·구직, 직업훈련(국민내일배움카드), 실업급여, 직업심리검사 등을 한곳에서 제공하는 사이트는?",
        "opts": [
            "고용24 (구 워크넷 통합)",
            "큐넷(Q-Net)",
            "커리어넷",
            "통계청 KOSIS"
        ],
        "ans": 0,
        "exp": "고용24는 기존 워크넷·고용보험·HRD-Net 등을 하나로 통합한 고용노동부 공식 디지털 고용서비스 플랫폼입니다."
    },
    {
        "id": 30, "subj": 3, "subj_name": "직업정보론",
        "q": "직업정보의 가공 및 제공 단계에서 상담사가 유의해야 할 사항으로 가장 적절하지 않은 것은?",
        "opts": [
            "내담자의 이해 수준에 맞게 전문 용어를 쉽게 풀어 제공한다.",
            "시각 자료나 표를 활용하여 가독성을 높인다.",
            "정보의 출처와 조사 시점을 명확히 밝혀 최신성을 확인하게 한다.",
            "내담자의 혼란을 막기 위해 상담사가 유망하다고 생각하는 1개 직업 정보만 선별해 제공한다."
        ],
        "ans": 3,
        "exp": "상담사는 편견 없이 객관적이고 다양한 직업정보를 제공하여 내담자가 스스로 비교·결정할 수 있도록 도와야 합니다."
    },

    # ==================== 4과목: 노동시장론 (31~40) ====================
    {
        "id": 31, "subj": 4, "subj_name": "노동시장론",
        "q": "노동수요의 임금탄력성을 결정하는 마셜-힉스(Marshall-Hicks)의 4가지 법칙 중, 노동수요가 더 탄력적이 되는 조건으로 옳은 것은?",
        "opts": [
            "노동을 자본 등 다른 생산요소로 대체하기 쉬울수록",
            "최종 생산물에 대한 수요가 비탄력적일수록",
            "총생산비에서 노동비용이 차지하는 비중이 작을수록",
            "다른 생산요소의 공급이 비탄력적일수록"
        ],
        "ans": 0,
        "exp": "노동수요가 탄력적인 조건(4가지 모두 '클수록/쉬울수록'): ① 최종재 수요 탄력성↑, ② 대체 가능성↑, ③ 총비용 중 노동비 비중↑, ④ 타 생산요소 공급 탄력성↑."
    },
    {
        "id": 32, "subj": 4, "subj_name": "노동시장론",
        "q": "임금이 일정 수준 이상으로 높아졌을 때 오히려 노동공급(근로시간)이 감소하는 '후방굴절 노동공급곡선'이 나타나는 이유는?",
        "opts": [
            "여가에 대한 소득효과가 대체효과보다 크기 때문이다.",
            "여가에 대한 대체효과가 소득효과보다 크기 때문이다.",
            "여가가 열등재이기 때문이다.",
            "노동의 한계생산성이 0보다 크기 때문이다."
        ],
        "ans": 0,
        "exp": "임금 상승 시 여가 기회비용 증가로 일을 더 하려는 '대체효과'보다, 소득 증가로 여가를 더 즐기려는 '소득효과'가 커지면 근로시간이 줄어듭니다(후방굴절)."
    },
    {
        "id": 33, "subj": 4, "subj_name": "노동시장론",
        "q": "구직자와 구인 기업 간의 정보 부족이나 직장을 옮기는 탐색 과정에서 일시적·자발적으로 발생하는 실업의 유형은?",
        "opts": [
            "마찰적 실업",
            "구조적 실업",
            "경기적 실업",
            "계절적 실업"
        ],
        "ans": 0,
        "exp": "마찰적 실업은 이직·탐색 과정의 정보 부족으로 발생(고용정보망 확충이 대책)하며, 구조적 실업은 산업 구조 변화·기술 불일치로 발생(직업훈련이 대책)합니다."
    },
    {
        "id": 34, "subj": 4, "subj_name": "노동시장론",
        "q": "어느 국가의 15세 이상 인구가 4,000만 명, 취업자가 2,400만 명, 실업자가 100만 명일 때, 이 국가의 실업률은?",
        "opts": [
            "2.5%",
            "4.0%",
            "4.2%",
            "6.0%"
        ],
        "ans": 1,
        "exp": "실업률 = (실업자 ÷ 경제활동인구) × 100. 경제활동인구 = 2,400만 + 100만 = 2,500만 명. 따라서 (100 ÷ 2,500) × 100 = 4.0%!"
    },
    {
        "id": 35, "subj": 4, "subj_name": "노동시장론",
        "q": "작업 환경이 위험하거나 불쾌하고 야간근무가 잦은 직종에 대해, 근로자를 유인하기 위해 더 높은 임금을 지급함으로써 발생하는 임금격차는?",
        "opts": [
            "보상적 임금격차",
            "인적자본 임금격차",
            "차별적 임금격차",
            "효율성 임금격차"
        ],
        "ans": 0,
        "exp": "보상적(균등화) 임금격차는 위험·불쾌감·고용불안 등 비금전적 불이익을 금전적 임금으로 보상해 주는 데서 발생합니다."
    },
    {
        "id": 36, "subj": 4, "subj_name": "노동시장론",
        "q": "기업이 시장균형임금보다 높은 임금을 지급함으로써 근로자의 태업을 방지하고 이직률을 낮추어 생산성을 높이려는 이론은?",
        "opts": [
            "효율성 임금이론",
            "임금기금설",
            "생존비 임금설",
            "한계생산력설"
        ],
        "ans": 0,
        "exp": "효율성 임금이론은 고임금이 오히려 근로 의욕 고취·이직 방지·우수 인력 유치를 통해 단위 노동비용을 낮춘다고 설명하며, 비자발적 실업의 원인이 되기도 합니다."
    },
    {
        "id": 37, "subj": 4, "subj_name": "노동시장론",
        "q": "단기 필립스곡선(Phillips Curve)이 나타내는 두 거시경제 변수 간의 관계로 옳은 것은?",
        "opts": [
            "실업률과 물가상승률(임금상승률) 간의 역(-)의 상충관계",
            "실업률과 물가상승률 간의 정(+)의 비례관계",
            "경제성장률과 고용률 간의 역(-)의 관계",
            "이자율과 저축률 간의 무관한 관계"
        ],
        "ans": 0,
        "exp": "단기 필립스곡선은 실업률이 낮아지면 물가(임금)상승률이 높아지는 우하향(역의 상충관계) 형태를 띱니다. (장기 필립스곡선은 자연실업률에서 수직)"
    },
    {
        "id": 38, "subj": 4, "subj_name": "노동시장론",
        "q": "완전경쟁 노동시장에서 시장균형임금보다 높은 수준으로 최저임금제를 실시할 경우 발생하는 이론적 효과로 옳은 것은?",
        "opts": [
            "노동공급이 노동수요를 초과하여 비자발적 실업이 발생한다.",
            "노동수요가 노동공급을 초과하여 구인난이 발생한다.",
            "고용량이 반드시 증가한다.",
            "시장임금에 아무런 변화가 없다."
        ],
        "ans": 0,
        "exp": "완전경쟁시장에서 균형임금 이상의 최저임금은 공급 증가·수요 감소를 유발해 초과공급(실업)을 발생시킵니다. (단, 수요독점 시장에서는 고용 증가 가능)"
    },
    {
        "id": 39, "subj": 4, "subj_name": "노동시장론",
        "q": "내부노동시장(Internal Labor Market)의 특징으로 옳지 않은 것은?",
        "opts": [
            "기업 내부의 행정적 규칙과 관행에 의해 임금과 배치가 결정된다.",
            "하위 입직구(Port of entry)를 통해 채용한 뒤 내부 승진을 중시한다.",
            "기업 특수적 숙련(직무훈련)이 중요하게 작용한다.",
            "외부 시장의 수요·공급 변화에 따라 수시로 대규모 해고와 외부 채용이 일어난다."
        ],
        "ans": 3,
        "exp": "내부노동시장은 외부 시장의 직접 경쟁으로부터 보호되며 장기근속·내부승진·기업특수적 숙련을 중시합니다."
    },
    {
        "id": 40, "subj": 4, "subj_name": "직업심리/노동시장론",
        "q": "노동시장의 분절을 설명하는 '이중노동시장론(Dual Labor Market Theory)'에서 1차 노동시장의 특징으로 옳은 것은?",
        "opts": [
            "고임금, 고용안정, 양호한 근로조건, 체계적인 내부 승진 기회",
            "저임금, 잦은 이직, 열악한 근로조건, 승진 기회 부족",
            "단순 반복 직무 위주의 임시·일용직 중심",
            "외부 노동시장 경쟁에 무방비로 노출됨"
        ],
        "ans": 0,
        "exp": "이중노동시장론은 노동시장이 대기업·정규직 중심의 '1차 시장(고임금·안정)'과 중소·비정규직 중심의 '2차 시장(저임금·불안정)'으로 단절되어 이동이 어렵다고 봅니다."
    },

    # ==================== 5과목: 노동관계법규 (41~50) ====================
    {
        "id": 41, "subj": 5, "subj_name": "노동관계법규",
        "q": "근로기준법상 법정 근로시간 및 연장근로 한도에 대한 설명으로 옳은 것은?",
        "opts": [
            "1주 근로시간은 휴게시간을 제외하고 40시간, 1일 8시간을 초과할 수 없으며 당사자 합의 시 1주 12시간 한도로 연장 가능하다.",
            "1주 근로시간은 휴게시간을 포함하여 40시간이며 연장근로는 1주 20시간까지 가능하다.",
            "1일 근로시간은 10시간, 1주 50시간이 법정 기준이다.",
            "사용자가 일방적으로 명령하면 주 16시간까지 연장근로가 가능하다."
        ],
        "ans": 0,
        "exp": "근로기준법 제50조·53조: 법정 근로시간 1주 40시간·1일 8시간(휴게 제외), 당사자 합의 시 1주 12시간 한도 연장 가능(최대 주 52시간)."
    },
    {
        "id": 42, "subj": 5, "subj_name": "노동관계법규",
        "q": "근로기준법상 사용자가 근로자를 해고(경영상 이유 포함)하려면 원칙적으로 적어도 며칠 전에 예고하여야 하는가?",
        "opts": [
            "7일 전",
            "14일 전",
            "30일 전",
            "60일 전"
        ],
        "ans": 2,
        "exp": "근로기준법 제26조: 해고 시 적어도 '30일 전'에 예고해야 하며, 30일 전에 예고하지 않으면 30일분 이상의 통상임금(해고예고수당)을 지급해야 합니다."
    },
    {
        "id": 43, "subj": 5, "subj_name": "노동관계법규",
        "q": "근로기준법상 1년간 80퍼센트 이상 출근한 근로자에게 부여해야 하는 기본 연차 유급휴가 일수는?",
        "opts": [
            "10일",
            "12일",
            "15일",
            "20일"
        ],
        "ans": 2,
        "exp": "근로기준법 제60조: 1년간 80% 이상 출근 시 15일의 유급휴가 부여. (계속근로기간 1년 미만 또는 80% 미만 출근 시 1개월 개근마다 1일 부여)"
    },
    {
        "id": 44, "subj": 5, "subj_name": "노동관계법규",
        "q": "고용보험법상 일반 근로자가 구직급여(실업급여)를 수급하기 위해 이직일 이전 18개월간 충족해야 하는 최소 피보험단위기간은?",
        "opts": [
            "90일 이상",
            "120일 이상",
            "180일 이상",
            "365일 이상"
        ],
        "ans": 2,
        "exp": "고용보험법 제40조: 이직일 이전 18개월간(초단시간근로자는 24개월간) 피보험단위기간이 통산하여 '180일 이상'이어야 구직급여 수급 자격이 인정됩니다."
    },
    {
        "id": 45, "subj": 5, "subj_name": "노동관계법규",
        "q": "근로자퇴직급여 보장법상 사용자가 퇴직급여 제도를 설정하여 퇴직금을 지급해야 하는 대상 근로자의 기준은?",
        "opts": [
            "계속근로기간 1년 이상, 4주간 평균 1주 소정근로시간 15시간 이상",
            "계속근로기간 6개월 이상, 1주 소정근로시간 15시간 이상",
            "계속근로기간 1년 이상, 1주 소정근로시간 40시간 이상",
            "계속근로기간 2년 이상, 1주 소정근로시간 20시간 이상"
        ],
        "ans": 0,
        "exp": "계속근로기간 1년 미만인 근로자 및 4주간 평균 1주 소정근로시간이 15시간 미만인 초단시간근로자는 퇴직급여 지급 대상에서 제외됩니다."
    },
    {
        "id": 46, "subj": 5, "subj_name": "노동관계법규",
        "q": "남녀고용평등과 일·가정 양립 지원에 관한 법률상 사업주가 실시해야 하는 '직장 내 성희롱 예방 교육'의 의무 주기는?",
        "opts": [
            "매월 1회 이상",
            "분기별 1회 이상",
            "매년 1회 이상",
            "2년마다 1회 이상"
        ],
        "ans": 2,
        "exp": "남녀고용평등법 제13조: 사업주는 직장 내 성희롱을 예방하기 위해 '매년 1회 이상' 성희롱 예방 교육을 실시해야 합니다."
    },
    {
        "id": 47, "subj": 5, "subj_name": "노동관계법규",
        "q": "직업안정법상 국내 유료직업소개사업을 하려는 자가 거쳐야 하는 행정 절차는?",
        "opts": [
            "시장·군수·구청장에게 등록",
            "고용노동부장관에게 허가",
            "시·도지사에게 신고",
            "별도 절차 없이 자유 영업"
        ],
        "ans": 0,
        "exp": "직업안정법: 국내 무료직업소개사업은 시장·군수·구청장에게 '신고', 국내 유료직업소개사업은 시장·군수·구청장에게 '등록'해야 합니다! (국외 유료는 고용노동부장관 등록)"
    },
    {
        "id": 48, "subj": 5, "subj_name": "노동관계법규",
        "q": "근로기준법상 근로시간이 8시간인 경우, 사용자가 근로시간 도중에 부여해야 하는 최소 휴게시간은?",
        "opts": [
            "30분 이상",
            "1시간 이상",
            "1시간 30분 이상",
            "2시간 이상"
        ],
        "ans": 1,
        "exp": "근로기준법 제54조: 근로시간 4시간인 경우 30분 이상, 8시간인 경우 '1시간 이상'의 휴게시간을 근로시간 도중에 주어야 합니다."
    },
    {
        "id": 49, "subj": 5, "subj_name": "노동관계법규",
        "q": "채용절차의 공정화에 관한 법률상 구인자가 구직자에게 직무 수행과 관련 없는 개인정보를 기초심사자료에 기재 요구하거나 수집해서는 안 되는 항목에 해당하는 것은?",
        "opts": [
            "구직자 본인의 용모·키·체중 등 신체적 조건 및 출신지역·혼인 여부·재산",
            "직무 관련 자격증 보유 여부",
            "직무 관련 경력 사항",
            "직무 수행에 필요한 어학 능력"
        ],
        "ans": 0,
        "exp": "채용절차법 제4조의3: 직무 수행에 필요하지 않은 용모·키·체중·출신지역·혼인여부·재산 및 직계존비속·형제자매의 학력·직업·재산 수집 금지!"
    },
    {
        "id": 50, "subj": 5, "subj_name": "노동관계법규",
        "q": "고용정책 기본법상 고용정책의 수립·시행에 관한 주요 사항을 심의하기 위해 고용노동부에 두는 기구는?",
        "opts": [
            "고용정책심의회",
            "중앙노동위원회",
            "최저임금위원회",
            "산업재해보상보험심사위원회"
        ],
        "ans": 0,
        "exp": "고용정책 기본법 제10조: 고용에 관한 주요 사항을 심의·조정하기 위해 고용노동부에 '고용정책심의회'를 둡니다."
    }
]

q_json = json.dumps(QUESTIONS, ensure_ascii=False)

html_doc = f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>2027 직업상담사 2급 필기 CBT 기출 마스터 (5과목 50문항)</title>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;600;700;900&display=swap" rel="stylesheet">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    font-family: 'Noto Sans KR', sans-serif;
    background: #0b1120;
    color: #f1f5f9;
    padding: 14px 12px 70px;
    line-height: 1.6;
  }}
  .wrap {{ max-width: 920px; margin: 0 auto; }}
  .hero {{
    background: linear-gradient(135deg, #1e293b, #0f172a);
    border: 1.5px solid #38bdf8;
    border-radius: 12px;
    padding: 16px 20px;
    margin-bottom: 14px;
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 10px;
  }}
  .hero h1 {{ font-size: 1.2rem; font-weight: 900; color: #fbbf24; }}
  .hero p {{ font-size: 0.84rem; color: #94a3b8; margin-top: 3px; }}
  .mode-box {{ display: flex; gap: 6px; flex-wrap: wrap; }}
  .btn {{
    border: 1px solid #334155; background: #1e293b; color: #e2e8f0;
    padding: 7px 12px; border-radius: 7px; font-size: 0.83rem; font-weight: 700;
    cursor: pointer; transition: all 0.15s; text-decoration: none; display: inline-flex; align-items: center; gap: 4px;
  }}
  .btn:hover {{ border-color: #38bdf8; }}
  .btn.active {{ background: #fbbf24; color: #451a03; border-color: #f59e0b; }}
  .btn.primary {{ background: #0284c7; color: #fff; border-color: #38bdf8; }}
  .btn.green {{ background: #10b981; color: #022c22; border-color: #34d399; }}
  .btn.rose {{ background: #e11d48; color: #fff; border-color: #f43f5e; }}

  .tabs {{
    display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 12px;
    background: #111827; padding: 10px; border-radius: 10px; border: 1px solid #1f2937;
  }}
  .status-bar {{
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 8px;
    margin-bottom: 14px; padding: 10px 14px; border-radius: 10px;
    background: #111827; border: 1px solid #334155; font-size: 0.85rem; font-weight: 700;
  }}
  .prog-track {{ width: 100%; height: 7px; background: #1e293b; border-radius: 99px; overflow: hidden; margin-top: 6px; }}
  .prog-fill {{ height: 100%; background: linear-gradient(90deg, #38bdf8, #fbbf24); width: 0%; transition: width 0.25s; }}

  .q-card {{
    background: #111827; border: 1.5px solid #334155; border-radius: 12px;
    padding: 18px 20px; margin-bottom: 14px;
  }}
  .q-meta {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; gap: 8px; flex-wrap: wrap; }}
  .subj-tag {{ background: rgba(56,189,248,0.16); color: #38bdf8; padding: 3px 9px; border-radius: 5px; font-size: 0.78rem; font-weight: 800; }}
  .q-num {{ color: #fbbf24; font-weight: 900; font-size: 0.95rem; }}
  .q-text {{ font-size: 1.02rem; font-weight: 700; color: #f8fafc; margin-bottom: 14px; line-height: 1.65; }}

  .opts {{ display: flex; flex-direction: column; gap: 8px; }}
  .opt-btn {{
    text-align: left; width: 100%; padding: 11px 14px; border-radius: 8px;
    border: 1.5px solid #334155; background: #1e293b; color: #e2e8f0;
    font-size: 0.93rem; font-weight: 600; cursor: pointer; display: flex; gap: 10px; align-items: flex-start;
    transition: all 0.15s; font-family: inherit;
  }}
  .opt-btn:hover {{ border-color: #38bdf8; background: #26354d; }}
  .opt-num {{
    flex-shrink: 0; width: 22px; height: 22px; line-height: 22px; text-align: center;
    border-radius: 50%; background: #0f172a; color: #94a3b8; font-size: 0.78rem; font-weight: 800;
  }}
  .opt-btn.selected {{ border-color: #38bdf8; background: rgba(2,132,199,0.22); }}
  .opt-btn.selected .opt-num {{ background: #38bdf8; color: #082f49; }}
  .opt-btn.correct {{ border-color: #10b981 !important; background: rgba(16,185,129,0.2) !important; color: #ecfdf5; }}
  .opt-btn.correct .opt-num {{ background: #10b981; color: #022c22; }}
  .opt-btn.wrong {{ border-color: #f43f5e !important; background: rgba(244,63,94,0.2) !important; color: #fff1f2; }}
  .opt-btn.wrong .opt-num {{ background: #f43f5e; color: #fff; }}

  .exp-box {{
    margin-top: 12px; padding: 12px 14px; border-radius: 8px;
    background: rgba(251,191,36,0.1); border-left: 4px solid #fbbf24;
    font-size: 0.88rem; color: #fef3c7; display: none;
  }}
  .exp-box.show {{ display: block; }}

  .result-panel {{
    background: #111827; border: 2px solid #fbbf24; border-radius: 12px;
    padding: 20px; margin-bottom: 16px; display: none;
  }}
  .result-panel.show {{ display: block; }}
  .score-grid {{
    display: grid; grid-template-columns: repeat(auto-fit, minmax(145px, 1fr)); gap: 8px; margin-top: 12px;
  }}
  .score-cell {{
    background: #1e293b; border: 1px solid #334155; border-radius: 8px; padding: 10px; text-align: center;
  }}
  .score-cell.fail {{ border-color: #f43f5e; background: rgba(244,63,94,0.12); }}
  .score-cell.pass {{ border-color: #10b981; background: rgba(16,185,129,0.12); }}
</style>
</head>
<body>
<div class="wrap">
  <header class="hero">
    <div>
      <h1>🎯 2027 직업상담사 2급 필기 CBT 기출 마스터</h1>
      <p>5과목 × 10문항 = 50문항 (과목당 40점 과락 · 평균 60점 합격 기준 자동 판정)</p>
    </div>
    <div class="mode-box">
      <button class="btn active" id="mode-study" onclick="setMode('study')">📖 학습 모드 (즉시 해설)</button>
      <button class="btn" id="mode-exam" onclick="setMode('exam')">⏱️ 실전 CBT 모드</button>
      <button class="btn green" onclick="gradeExam()">✅ 최종 채점</button>
      <button class="btn rose" onclick="resetAll()">🔄 초기화</button>
    </div>
  </header>

  <div class="result-panel" id="result-panel"></div>

  <nav class="tabs" id="subj-tabs">
    <button class="btn active" onclick="setSubj(0, this)">📚 전체 (50)</button>
    <button class="btn" onclick="setSubj(1, this)">1. 직업상담학 (10)</button>
    <button class="btn" onclick="setSubj(2, this)">2. 직업심리학 (10)</button>
    <button class="btn" onclick="setSubj(3, this)">3. 직업정보론 (10)</button>
    <button class="btn" onclick="setSubj(4, this)">4. 노동시장론 (10)</button>
    <button class="btn" onclick="setSubj(5, this)">5. 노동관계법규 (10)</button>
    <button class="btn rose" onclick="setSubj(-1, this)">❌ 오답만 보기</button>
  </nav>

  <div class="status-bar">
    <span id="stat-progress">풀이 현황: 0 / 50문항</span>
    <span id="stat-score">현재 정답: 0개 (0점)</span>
    <div class="prog-track"><div class="prog-fill" id="prog-fill"></div></div>
  </div>

  <main id="q-container"></main>
</div>

<script>
const QUESTIONS = {q_json};
const STORE_KEY = 'job_counselor_cbt_v1';
let mode = 'study'; // 'study' or 'exam'
let curSubj = 0;    // 0=all, 1..5=subj, -1=wrong only
let graded = false;
let answers = {{}};

try {{
  answers = JSON.parse(localStorage.getItem(STORE_KEY) || '{{}}');
}} catch (e) {{ answers = {{}}; }}

function save() {{
  try {{ localStorage.setItem(STORE_KEY, JSON.stringify(answers)); }} catch (e) {{}}
}}

function setMode(m) {{
  mode = m;
  graded = (m === 'study') ? false : graded;
  document.getElementById('mode-study').classList.toggle('active', m === 'study');
  document.getElementById('mode-exam').classList.toggle('active', m === 'exam');
  if (m === 'study') document.getElementById('result-panel').classList.remove('show');
  render();
}}

function setSubj(s, btn) {{
  curSubj = s;
  document.querySelectorAll('#subj-tabs .btn').forEach(b => b.classList.remove('active'));
  if (btn) btn.classList.add('active');
  render();
}}

function selectOpt(qid, optIdx) {{
  answers[qid] = optIdx;
  save();
  render();
}}

function gradeExam() {{
  graded = true;
  const subjNames = {{1:'1. 직업상담학', 2:'2. 직업심리학', 3:'3. 직업정보론', 4:'4. 노동시장론', 5:'5. 노동관계법규'}};
  const subjRight = {{1:0, 2:0, 3:0, 4:0, 5:0}};
  let totalRight = 0;
  QUESTIONS.forEach(q => {{
    if (answers[q.id] === q.ans) {{
      subjRight[q.subj]++;
      totalRight++;
    }}
  }});
  const avg = Math.round((totalRight / QUESTIONS.length) * 100);
  const hasFail = Object.values(subjRight).some(c => c * 10 < 40);
  const passed = !hasFail && avg >= 60;

  let cells = '';
  for (let s = 1; s <= 5; s++) {{
    const sc = subjRight[s] * 10;
    const isFail = sc < 40;
    cells += `<div class="score-cell ${{isFail ? 'fail' : 'pass'}}">
      <div style="font-size:0.78rem; color:#94a3b8;">${{subjNames[s]}}</div>
      <div style="font-size:1.25rem; font-weight:900; color:${{isFail ? '#fda4af' : '#34d399'}};">${{sc}}점</div>
      <div style="font-size:0.74rem; color:#cbd5e1;">${{subjRight[s]}}/10 ${{isFail ? '⚠️과락' : '✅통과'}}</div>
    </div>`;
  }}

  const rp = document.getElementById('result-panel');
  rp.innerHTML = `
    <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
      <h2 style="font-size:1.15rem; color:${{passed ? '#34d399' : '#fda4af'}};">
        ${{passed ? '🎉 합격 기준 통과!' : '📌 불합격 (보완 필요)'}} — 평균 ${{avg}}점 (${{totalRight}}/50)
      </h2>
      <span style="font-size:0.82rem; color:#94a3b8;">합격 기준: 과목당 40점 이상 & 평균 60점 이상</span>
    </div>
    <div class="score-grid">${{cells}}</div>
  `;
  rp.classList.add('show');
  rp.scrollIntoView({{ behavior: 'smooth', block: 'start' }});
  render();
}}

function resetAll() {{
  if (!confirm('모든 풀이 기록을 초기화할까요?')) return;
  answers = {{}};
  graded = false;
  save();
  document.getElementById('result-panel').classList.remove('show');
  render();
}}

function render() {{
  const answeredCnt = Object.keys(answers).length;
  let rightCnt = 0;
  QUESTIONS.forEach(q => {{ if (answers[q.id] === q.ans) rightCnt++; }});
  document.getElementById('stat-progress').textContent = `풀이 현황: ${{answeredCnt}} / ${{QUESTIONS.length}}문항`;
  const showScore = (mode === 'study' || graded);
  document.getElementById('stat-score').textContent = showScore
    ? `현재 정답: ${{rightCnt}}개 (${{Math.round(rightCnt / QUESTIONS.length * 100)}}점)`
    : `실전 CBT 진행 중 (채점 전)`;
  document.getElementById('prog-fill').style.width = `${{(answeredCnt / QUESTIONS.length) * 100}}%`;

  const list = QUESTIONS.filter(q => {{
    if (curSubj === 0) return true;
    if (curSubj === -1) return answers[q.id] !== undefined && answers[q.id] !== q.ans;
    return q.subj === curSubj;
  }});

  const box = document.getElementById('q-container');
  if (list.length === 0) {{
    box.innerHTML = `<div class="q-card" style="text-align:center; color:#94a3b8; padding:36px;">표시할 문항이 없습니다. (오답이 없거나 아직 풀지 않으셨습니다!)</div>`;
    return;
  }}

  const nums = ['①', '②', '③', '④'];
  box.innerHTML = list.map(q => {{
    const pick = answers[q.id];
    const reveal = (mode === 'study' && pick !== undefined) || graded;
    const optsHtml = q.opts.map((o, idx) => {{
      let cls = 'opt-btn';
      if (pick === idx) cls += ' selected';
      if (reveal) {{
        if (idx === q.ans) cls += ' correct';
        else if (pick === idx && idx !== q.ans) cls += ' wrong';
      }}
      return `<button class="${{cls}}" onclick="selectOpt(${{q.id}}, ${{idx}})">
        <span class="opt-num">${{nums[idx]}}</span>
        <span>${{o}}</span>
      </button>`;
    }}).join('');

    return `
      <section class="q-card">
        <div class="q-meta">
          <span class="q-num">문항 ${{q.id}}</span>
          <span class="subj-tag">${{q.subj}}과목 · ${{q.subj_name}}</span>
        </div>
        <div class="q-text">${{q.q}}</div>
        <div class="opts">${{optsHtml}}</div>
        <div class="exp-box ${{reveal ? 'show' : ''}}">
          <strong>💡 정답: ${{nums[q.ans]}}</strong> — ${{q.exp}}
        </div>
      </section>
    `;
  }}).join('');
}}

render();
</script>
</body>
</html>
'''

open('job_counselor_cbt.html', 'w', encoding='utf-8').write(html_doc)
shutil.copyfile('job_counselor_cbt.html', '../job_counselor_cbt.html')

# JS syntax check
sc = re.search(r'<script>([\s\S]*?)</script>', html_doc).group(1)
open('tmp_cbt.js', 'w', encoding='utf-8').write(sc)
r = subprocess.run(['node', '--check', 'tmp_cbt.js'], capture_output=True, text=True)
print('node --check rc:', r.returncode, r.stderr)
assert r.returncode == 0
os.remove('tmp_cbt.js')
print('Built job_counselor_cbt.html successfully! questions:', len(QUESTIONS))
