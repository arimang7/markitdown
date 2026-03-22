

<!-- PAGE 1 -->


# Description:
# Claude Skill Building Guide
Claude를 위한 전문가급 스킬 구축 및 최적화 전략 전체 가이드

Anthropic Documentation | Professional Implementation


<!-- PAGE 2 -->


# Description:
# 스킬(Skill)이란 무엇인가?

스킬은 Claude에게 특정 작업이나 워크플로우를 처리하는 방법을 가르치는 일련의 지침 패키지입니다.

* **재사용성**: 매 대화마다 선호도나 프로세스를 다시 설명할 필요가 없습니다.
* **강력한 워크플로우**: 프론트엔드 디자인, 연구 방법론, 스타일 가이드 준수 문서화 등에 최적입니다.
* **MCP 연동**: 도구 액세스를 신뢰할 수 있는 최적화된 워크플로우로 전환합니다.


<!-- PAGE 3 -->


# Description:
# 핵심 설계 원칙

### 점진적 공개
시스템 프롬프트에는 메타데이터만 로드하고, 필요할 때만 상세 지침과 참조 파일을 로드하여 토큰 효율성을 극대화합니다.

### 조합성
Claude는 여러 스킬을 동시에 로드할 수 있습니다. 각 스킬은 다른 기능과 독립적으로 작동하며 조화를 이루어야 합니다.

### 이식성
한 번 구축한 스킬은 Claude.ai, Claude Code, API 등 모든 환경에서 수정 없이 동일하게 작동합니다.

***

### 핵심 설계 원칙 구조도
```mermaid
graph LR
    A[핵심 설계 원칙] --> B[점진적 공개]
    A --> C[조합성]
    A --> D[이식성]

    subgraph 원칙 내용
    B --> B1[토큰 효율성 극대화]
    C --> C1[독립적 스킬 조합]
    D --> D1[환경 간 호환성]
    end
```


<!-- PAGE 4 -->


# Description:
# 스킬 폴더 및 기술 요구사항

스킬은 특정 구조를 가진 폴더 형태로 구성됩니다.

| 파일/폴더 | 필수 여부 | 설명 |
| :--- | :--- | :--- |
| **SKILL.md** | 필수(Required) | YAML 프런트매터와 Markdown 지침을 포함하는 핵심 파일 |
| **scripts/** | 선택(Optional) | Python, Bash 등 실행 가능한 코드 포함 |
| **references/** | 선택(Optional) | 필요할 때만 로드되는 추가 문서 및 가이드 |
| **assets/** | 선택(Optional) | 템플릿, 폰트, 아이콘 등 출력물에 사용되는 자산 |

```mermaid
graph TD
    A[스킬 폴더] --> B[SKILL.md]
    A --> C[scripts/]
    A --> D[references/]
    A --> E[assets/]
```


<!-- PAGE 5 -->


# Description:
# 스킬 사용 사례의 3대 카테고리

```mermaid
graph LR
    A[문서 및 자산 생성]
    B[워크플로우 자동화]
    C[MCP 기능 강화]

    subgraph "상세 내용"
    A --> A1["일관된 고품질의 프리젠테이션, 앱, 코드 등을 생성. 스타일 가이드와 체크리스트 포함."]
    B --> B1["다단계 프로세스를 위한 단계별 가이드와 검증 게이트를 제공하여 일관된 방법론 적용."]
    C --> C1["원시 도구 액세스 위에 도메인 전문 지식을 결합하여 도구 사용의 정확도와 맥락을 최적화."]
    end
```

### 상세 설명

*   **문서 및 자산 생성**
    *   일관된 고품질의 프리젠테이션, 앱, 코드 등을 생성. 스타일 가이드와 체크리스트 포함.

*   **워크플로우 자동화**
    *   다단계 프로세스를 위한 단계별 가이드와 검증 게이트를 제공하여 일관된 방법론 적용.

*   **MCP 기능 강화**
    *   원시 도구 액세스 위에 도메인 전문 지식을 결합하여 도구 사용의 정확도와 맥락을 최적화.


<!-- PAGE 6 -->


# Description:
# YAML 프런트매터 : 스킬의 '뇌'

Claude가 스킬 로드 여부를 결정하는 가장 중요한 메타데이터입니다.

*   **name:** kebab-case 형식을 사용해야 함. (예: my-cool-skill)
*   **description:** '무엇'을 하는지, '언제' 트리거되는지 명시.
*   **trigger phrases:** 사용자가 말할 수 있는 구체적인 문구를 포함.
*   ⚠️ **제한사항:** XML 태그(< >) 사용 금지, 'claude' 접두사 예약됨.

```mermaid
graph LR
    subgraph CodeBlock [ ]
    direction TB
    A["name: frontend-design<br>description: 웹 컴포넌트와 인터페이스를 생성합니다. 사용자가<br>\"디자인 명세\", \"코드 생성\"을 요청할 때 사용하세요."]
    end
```


<!-- PAGE 7 -->


# Description:
# 성공 기준 및 메트릭 정의

## 90%
**트리거 정확도**

### 정량적 및 정성적 지표
* **트리거율:** 관련 쿼리의 90% 이상에서 자동 활성화.
* **도구 호출 수:** 워크플로우를 완료하는 데 필요한 최소한의 호출 수.
* **사용자 만족도:** 추가 질문 없이 한 번에 워크플로우가 완료되는지 확인.
* **일관성:** 여러 세션에 걸쳐 동일한 요청에 대해 일관된 구조의 결과 출력.


<!-- PAGE 8 -->


# Description:
# 테스트 및 반복 프로세스

```mermaid
graph LR
    step1["1. 수동 테스트<br/><br/>Claude.ai에서 직접 쿼리를<br/>실행하여 동작 확인."]
    step2["2. 스크립트 테스트<br/><br/>Claude Code를 통해 반복<br/>가능한 검증 케이스 자동화."]
    step3["3. 프로그램 테스트<br/><br/>API를 사용하여 정의된 테스트<br/>세트에 대해 체계적 실행."]
    step4["4. 피드백 반복<br/><br/>실제 사용 데이터를 바탕으로<br/>지침 및 트리거 수정."]

    step1 --> step2
    step2 --> step3
    step3 --> step4
```


<!-- PAGE 9 -->


# Description:
# 배포 및 공유 전략

### 👥 조직 내 배포
관리자는 설정 > 기능 > 스킬을 통해 워크스페이스 전체에 스킬을 배포하고 중앙 집중식으로 업데이트를 관리할 수 있습니다.

###  </> API 기반 활용
/v1/skills 엔드포인트를 통해 에이전트 시스템에서 프로그래밍 방식으로 스킬을 제어하고 대규모 배포를 수행합니다.

***

**PRO TIP:** GitHub에 공개 리포지토리를 만들고, 설치 가이드와 스크린샷이 포함된 명확한 README를 작성하여 신뢰성을 높이세요.


<!-- PAGE 10 -->


# Description:
# 고급 워크플로우 패턴

초기 도입자와 팀이 구축한 5가지 핵심 패턴:

* **순차적 워크플로우:** 명확한 단계별 주문 및 검증.
* **Multi-MCP 조정:** 여러 서비스(Figma-Slack 등) 간의 협업.
* **반복적 개선:** 품질 임계값에 도달할 때까지 루프 실행.
* **맥락 인식 도구 선택:** 데이터 유형에 따른 스마트 결정.
* **도메인 특화 지능:** 금융 준수 등 전문 지식 임베딩.

---

## FLOWCHART
At vero eos et accusamus et iusto odio dignissimos ducimus qui blanditiis praesentium voluptatum deleniti atque corrupti quos dolores et quas molestias excepturi sint occaecati cupiditate

```mermaid
graph LR
    subgraph Decision_Area
        D[DECISION]
    end

    subgraph Processes
        P1[PROCESS 1]
        P2[PROCESS 2]
        P3[PROCESS 3]
    end

    subgraph Action_Area
        A[ACTION]
    end

    D --> P1
    D --> P2
    D --> P3

    P1 -.-> A
    P2 -.-> A
    P3 -.-> A
```


<!-- PAGE 11 -->


# Description:
# 문제 해결 및 최적화

```mermaid
graph LR
    A[트리거가 안 됨] --> B[설명 필드를 구체화하세요. 사용자가 실제로 사용할 '동사'와 '트리거 문구'를 포함해야 합니다.]
    C[과도하게 트리거 됨] --> D[부정 트리거(DO NOT use for...)를 추가하고, 스킬의 범위를 더 좁게 정의하세요.]
```

### 성능 저하 및 레이턴시
* SKILL.md의 크기를 5,000단어 미만으로 유지하세요.
* 동시에 활성화된 스킬 수를 20-50개 미만으로 관리하세요.
* 상세 문서는 references/ 폴더로 옮겨 점진적 공개를 실천하세요.


<!-- PAGE 12 -->


# Description:
# 시작할 준비가 되셨나요?

skill-creator 스킬을 사용하여 첫 번째 초안을 생성해 보세요.

```mermaid
graph TD
    A[anthropics/skills]
    B[공식 문서]
    C[개발자 포럼]
```

© 2026 Anthropic. All rights reserved.


<!-- PAGE 13 -->


# Description:
# Image Sources

*   https://img.freepik.com/premium-vector/modern-tech-purple-background-with-abstract-style_95742-572.jpg
    Source: www.freepik.com

*   https://png.pngtree.com/png-clipart/20250106/original/pngtree-file-folder-icon-representing-organization-and-digital-storage-png-image_18815155.png
    Source: pngtree.com

*   https://cdn.prod.website-files.com/5efb0b7816032fd33ce6059c/62d5ba2d8421b161d7433fcc_Group%20201914.png
    Source: www.numerro.io

*   https://www.slidekit.com/wp-content/uploads/2022/09/Dark-Theme-Workflow-Chart-Template-for-Powerpoint.jpg
    Source: www.slidekit.com
