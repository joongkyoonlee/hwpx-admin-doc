# HWPX Admin Doc MCP 1.1.0

운영 엔드포인트: https://hwpx-admin-doc-mcp.jklee-2fa.workers.dev/mcp

- 웹 변환기: https://hwpx-admin-doc-mcp.jklee-2fa.workers.dev
- 상태: https://hwpx-admin-doc-mcp.jklee-2fa.workers.dev/health
- 전송: stateless Streamable HTTP(JSON-RPC), 2025-11-25 및 호환 초기화 프로토콜
- 인증: 공개 도구, 별도 사용자 계정 없음.
- 도구: `validate_admin_document`(제목·요약·위계·표 구조 검증), `generate_hwpx`(실제 HWPX 바이너리 및 검증 결과 반환)
- 포함된 별도 Python 변환기는 오프라인 사용용으로 유지합니다.
- 원고 24,000자·350줄 상한, 표 8열·100행 제한. 구조 검사 결과는 기관 규정이나 사실관계를 인증하지 않습니다.
- 원고와 파일은 응답 생성에만 사용되며 서버에 문서를 저장하지 않습니다. Cloudflare 인프라 메타데이터 처리는 [개인정보처리방침](../PRIVACY.md)을 참고하세요. 비공개·기밀·개인정보는 전송하지 마세요.

Cloudflare Worker 코드: `worker.mjs`. 추가 패키지 없이 Web APIs로 동작합니다. Worker의 이름은 `hwpx-admin-doc-mcp`이며 compatibility date는 2026-12-30입니다. 도메인 인증 토큰이 필요한 경우 `OPENAI_DOMAIN_CHALLENGE` 환경 바인딩을 통해 제공하도록 구현했으며, 토큰을 저장소에 커밋하지 마세요.
