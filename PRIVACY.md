# HWPX Admin Doc 개인정보처리방침 / Privacy Policy

**시행일:** 2026년 12월 30일  
**개발자·운영자:** 이중균 (Joongkyoon Lee) · [공식 프로젝트](MARKETPLACE.md)

## 1. 적용 범위
이 방침은 HWPX Admin Doc 스킬의 공개 배포본과 개발자의 기술 지원 활동에 적용합니다. ChatGPT, Codex 및 GitHub 등 독립 서비스의 데이터 처리는 각 서비스의 정책에 따라 이루어집니다.

## 2. 스킬 및 원격 MCP의 데이터 처리
기존 로컬 스킬은 사용자가 제공한 원고와 서식 템플릿을 실행 환경에서 처리합니다. 포함된 로컬 Python 변환기는 외부 네트워크를 호출하지 않습니다.

HWPX Admin Doc 1.1.0에는 선택적으로 사용하는 원격 MCP 서버와 웹 변환기가 추가되었습니다. 사용자가 원격 문서 생성 또는 검증 기능을 요청하면 해당 요청의 원고 텍스트 및 선택한 파일명이 HTTPS를 통해 Cloudflare Workers의 서버(https://hwpx-admin-doc-mcp.jklee-2fa.workers.dev)로 전송되어 문서 구조 검사 또는 HWPX 변환에 사용됩니다. 도구 결과는 요청 응답으로 반환됩니다. 서버는 원고와 결과물을 데이터베이스, 파일 저장소 또는 캐시에 별도로 보존하지 않도록 구성되어 있습니다. 별도 사용자 계정 등록, 결제, 문서 내용에 대한 광고·추적 기능을 제공하지 않습니다.

Cloudflare 서비스 운영 과정에서 요청 시간, 요청 경로, 상태코드, IP 주소 등 연결·보안·서비스 운영 메타데이터가 Cloudflare에 의해 처리될 수 있습니다. 개발자는 요청 원고 또는 생성 파일 내용을 애플리케이션 로그에 기록하지 않도록 구현하였습니다. 서비스 보안·운영 진단 정보에는 Cloudflare 정책 및 해당 계정의 운영 설정이 적용됩니다. Cloudflare가 인프라 제공자이며, 데이터 처리는 이용 위치와 일치하는 지역에서만 진행된다고 보장하지 않습니다.

ChatGPT, Codex, Cloudflare 및 GitHub의 서비스 데이터 처리는 각 서비스의 정책과 이용자 설정을 따릅니다. 원격 MCP 및 웹 변환기에는 개인정보, 미공개 행정자료, 인증정보 또는 소속 기관의 보안규정상 외부 반출이 금지된 내용을 보내지 마세요. 그런 자료는 해당 기관에서 허용한 로컬 실행 환경에서만 처리해야 합니다.

## 3. 지원 문의
이용자가 [GitHub Issues](https://github.com/joongkyoonlee/hwpx-admin-doc/issues)에 자발적으로 게시한 문의 내용과 공개 프로필·첨부자료는 오류 확인 및 답변을 위해 열람될 수 있습니다. GitHub 이슈는 공개로 표시될 수 있으므로 개인정보, 비공개 문서, 인증정보를 올리지 마세요. 개발자는 문의를 처리하기 위한 목적 외에 지원 정보를 판매하거나 광고 목적으로 활용하지 않습니다. 개발자 별도 저장소에 문의 자료를 수집·보관하지 않으며, 이슈의 열람·보존·삭제는 GitHub의 기능과 정책의 영향을 받습니다.

## 4. 확인·정정·삭제 요청 및 문의
문의 게시물에 잘못된 정보가 있으면 GitHub에서 가능한 수정·삭제 기능을 이용하세요. 개발자의 조치가 필요한 경우 [기술 지원 페이지](SUPPORT.md)의 공식 채널을 통해 개인정보를 노출하지 않는 방식으로 요청할 수 있습니다. 플랫폼이 보유한 데이터의 관리 및 삭제는 각 플랫폼에서 제공하는 절차를 이용해야 합니다.

## 5. 변경
이 방침의 변경 내용은 본 페이지에 공개합니다.

## English summary
The original local Python converter does not make network calls. When a user chooses the remote MCP or web converter, the supplied manuscript and optional filename are sent by HTTPS to the Cloudflare-hosted worker for document validation or HWPX generation and returned in the response. The application does not persist manuscripts or generated files in a database, file store, or cache and does not log document contents. Cloudflare may process ordinary connection, security, and operational metadata under its policies. ChatGPT, Codex, Cloudflare and GitHub have their own data policies and settings. Do not send confidential or personal information to the remote service; use an authorized local execution environment instead. For support and privacy requests, see the [support page](SUPPORT.md).