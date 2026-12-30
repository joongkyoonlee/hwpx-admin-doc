// HWPX Admin Doc remote MCP, 1.1.0. Stateless. No persistent document storage.
// HWPX formatting ported from the project's MIT-licensed Python converter.
const VERSION="1.1.0";
const MIME="application/hwp+zip";
const TEMPLATE_GZ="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";
const MAX_CHARS=24000, MAX_BODY=150000, MAX_LINES=350;
const ENC=new TextEncoder(), DEC=new TextDecoder("utf-8",{fatal:true});
const STYLE={annex:[20,9],title:[21,12],meta:[22,14],sumhead:[24,17],summary:[23,18],hnum:[24,17],box:[24,17],bullet:[25,16],dash:[27,16],dot:[27,16],note:[27,18],caption:[45,17],body:[23,16],cellh:[45,21],cellc:[45,18],cell:[11,18]};
const BOLD={16:17,18:22,17:17,21:21,12:12,14:14,9:9};
const MARK={box:"□ ",bullet:" ○ ",dash:"  - ",dot:"   · ",note:"     ※ "};
const WIDTH=48190, HEIGHT=3400;
const FMT="\n원고의 제목은 '# 제목', 요약은 '> 문장', 항목은 □ ○ - ·, 표는 | 열 | 열 | 형식으로 작성하세요. 입력 자료의 사실관계는 확인하지 않습니다.";
const clean=(s)=>s.replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F\uFFFE\uFFFF]/g,"");
const esc=s=>clean(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");
function classify(line){
 const s=line.trim(); if(!s||s.startsWith("//"))return ["skip",""];
 if(s.startsWith("[별첨]"))return ["annex",s.slice(4).trim()];
 if(s.startsWith("# "))return ["title",s.slice(2).trim()];
 if(s.startsWith("@ "))return ["meta",s.slice(2).trim()];
 if(s.startsWith("> "))return ["summary",s.slice(2).trim()];
 if(s.startsWith("|")&&s.endsWith("|"))return ["row",s];
 if(s.startsWith("<")&&s.endsWith(">"))return ["caption",s];
 if(s.startsWith("※"))return ["note",s.slice(1).trim()];
 if(/^(?:[ⅠⅡⅢⅣⅤ]\.|\d+\.|[가-힣]\.|\d+\)|[가-힣]\)|\(\d+\)|\([가-힣]\)|[①-⑮]|[㉮-㉻])\s/.test(s))return ["hnum",s];
 if(/^(□|\[\])/.test(s))return ["box",s.replace(/^(□|\[\])\s*/,"")];
 if(/^(○|\* )/.test(s))return ["bullet",s.replace(/^(○|\*)\s*/,"")];
 if(s.startsWith("- "))return ["dash",s.slice(2).trim()];
 if(/^(·|\. )/.test(s))return ["dot",s.replace(/^(·|\.)\s*/,"")];
 return ["body",s];
}
const splitRow=s=>s.slice(1,-1).split("|").map(c=>c.trim());
const separator=c=>c.length>0&&c.every(v=>/^:?-{2,}:?$/.test(v));
function parse(markup){
 if(typeof markup!=="string"||!markup.trim())throw new Error("비어 있지 않은 원고(markup)를 제공하세요.");
 if(markup.length>MAX_CHARS)throw new Error("원고는 24,000자 이하로 나누어 주세요.");
 const lines=clean(markup).replace(/\r\n?/g,"\n").split("\n");
 if(lines.length>MAX_LINES)throw new Error("원고는 350줄 이하로 나누어 주세요.");
 const items=[];let pending=[];
 const flush=()=>{if(pending.length){items.push({kind:"table",line:pending[0].line,rows:pending.map(x=>x.cells)});pending=[];}};
 lines.forEach((line,i)=>{
  const [kind,value]=classify(line);if(kind==="skip")return;
  if(kind==="row"){
   const cells=splitRow(value);
   if(cells.length>8||cells.some(x=>x.length>350))throw new Error("표는 최대 8열, 셀당 350자로 제한됩니다.");
   if(!separator(cells)){pending.push({line:i+1,cells});if(pending.length>100)throw new Error("표는 100행 이하로 나누어 주세요.");}
  } else{flush();items.push({kind,value,line:i+1});}
 });flush();
 if(!items.length)throw new Error("실제 문서 내용이 없습니다.");
 return items;
}
function validation(items){
 const findings=[];const add=(code,message,level="warning",line)=>findings.push({code,level,message,...(line?{line}:{})});
 const titles=items.filter(x=>x.kind==="title");
 const sums=items.filter(x=>x.kind==="summary");
 if(!titles.length)add("missing_title","'# 제목' 형식의 문서 제목을 추가하세요.");
 if(titles.length>1)add("multiple_titles","첫 제목만 문서 제목으로 사용됩니다.", "info",titles[1].line);
 if(!sums.length)add("missing_summary","문서의 목적과 핵심 내용을 앞부분에 요약하세요.");
 if(sums.length&&items.findIndex(x=>x.kind==="summary")>items.findIndex(x=>!["annex","title","meta","summary"].includes(x.kind))&&items.some(x=>!["annex","title","meta","summary"].includes(x.kind)))add("summary_position","요약을 본문 앞에 배치하세요.","warning",sums[0].line);
 if(!items.some(x=>["box","hnum"].includes(x.kind)))add("missing_heading","필요에 따라 번호 또는 □ 기호로 주요 항목을 나누세요.","info");
 let tableCount=0;for(let i=0;i<items.length;i++){const x=items[i];if(x.kind!=="table")continue;tableCount++;
  if(!items[i-1]||items[i-1].kind!=="caption")add("missing_table_caption","표 앞에 '< 표 제목 >' 형식의 제목을 추가하세요.","warning",x.line);
  if(new Set(x.rows.map(r=>r.length)).size>1)add("uneven_table","표의 행마다 열 수가 다릅니다. 누락된 값을 확인하세요.","warning",x.line);
  if(!items[i+1]||!["body","bullet","dash","dot","note"].includes(items[i+1].kind))add("missing_table_explanation","표 뒤에 핵심 내용을 설명하는 문장을 추가하세요.","warning",x.line);
 }
 const levels={box:0,bullet:1,dash:2,dot:3};let last=-1;
 for(const x of items){if(x.kind==="hnum"){last=0;continue;}if(!(x.kind in levels))continue;const n=levels[x.kind];if(n>last+1)add("skipped_bullet_level","항목기호 위계가 건너뛰었습니다. 상위 항목을 먼저 배치하세요.","warning",x.line);last=n;}
 return {title:titles[0]?.value||null,summary_count:sums.length,paragraph_count:items.length-tableCount,table_count:tableCount,findings,warning_count:findings.filter(x=>x.level==="warning").length,notes:"구조 검사 결과이며 최신 기관 규정 또는 사실관계를 법적·공식적으로 인증하지 않습니다."};
}
function section(items,src){
 let id=1000;const next=()=>++id;
 const head=src.slice(0,src.indexOf("<hp:p ")),secpr=src.match(/<hp:secPr\b[\s\S]*?<\/hp:secPr>/)?.[0]||"";
 if(!head||!secpr)throw new Error("서식 템플릿 오류");
 const run=(text,c)=>{const parts=text.split(/\*\*(.+?)\*\*/g);return parts.map((t,i)=>t?'<hp:run charPrIDRef="'+(i%2?(BOLD[c]||c):c)+'"><hp:t>'+esc(t)+'</hp:t></hp:run>':"").join("")||'<hp:run charPrIDRef="'+c+'"><hp:t/></hp:run>';};
 const p=(kind,text,extra="",inCell=false)=>{const [a,c]=STYLE[kind];return '<hp:p id="'+next()+'" paraPrIDRef="'+a+'" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">'+extra+run((inCell?"":MARK[kind]||"")+text,c)+'</hp:p>';};
 const table=(rows,extra="")=>{
  const cols=Math.max(...rows.map(r=>r.length)),w=Math.floor(WIDTH/cols),height=HEIGHT*rows.length;
  const trs=rows.map((row,r)=>"<hp:tr>"+Array.from({length:cols},(_,c)=>{
   const v=row[c]||"",h=r===0,kind=h?"cellh":v.length<=12?"cellc":"cell",cw=c===cols-1?WIDTH-w*(cols-1):w;
   return '<hp:tc name="" header="'+(h?1:0)+'" hasMargin="0" protect="0" editable="0" dirty="0" borderFillIDRef="'+(h?7:6)+'"><hp:subList id="" textDirection="HORIZONTAL" lineWrap="BREAK" vertAlign="CENTER" linkListIDRef="0" linkListNextIDRef="0" textWidth="0" textHeight="0" hasTextRef="0" hasNumRef="0">'+p(kind,v,"",true)+'</hp:subList><hp:cellAddr colAddr="'+c+'" rowAddr="'+r+'"/><hp:cellSpan colSpan="1" rowSpan="1"/><hp:cellSz width="'+cw+'" height="'+HEIGHT+'"/><hp:cellMargin left="510" right="510" top="141" bottom="141"/></hp:tc>';
  }).join("")+"</hp:tr>").join("");
  return '<hp:p id="'+next()+'" paraPrIDRef="45" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">'+extra+'<hp:run charPrIDRef="18"><hp:tbl id="'+next()+'" zOrder="0" numberingType="TABLE" textWrap="TOP_AND_BOTTOM" textFlow="BOTH_SIDES" lock="0" dropcapstyle="None" pageBreak="CELL" repeatHeader="1" rowCnt="'+rows.length+'" colCnt="'+cols+'" cellSpacing="0" borderFillIDRef="6" noAdjust="0"><hp:sz width="'+WIDTH+'" widthRelTo="ABSOLUTE" height="'+height+'" heightRelTo="ABSOLUTE" protect="0"/><hp:pos treatAsChar="1" affectLSpacing="0" flowWithText="1" allowOverlap="0" holdAnchorAndSO="0" vertRelTo="PARA" horzRelTo="PARA" vertAlign="TOP" horzAlign="LEFT" vertOffset="0" horzOffset="0"/><hp:outMargin left="0" right="0" top="0" bottom="0"/><hp:inMargin left="283" right="283" top="141" bottom="141"/>'+trs+'</hp:tbl><hp:t/></hp:run></hp:p>';
 };
 let body=[],titleDone=false,summaryDone=false;
 for(const x of items){
  let kind=x.kind;const extra=body.length===0?'<hp:run charPrIDRef="12">'+secpr+'</hp:run>':"";
  if(kind==="table"){body.push(table(x.rows,extra));continue;}
  if(kind==="title"){if(titleDone)kind="hnum";else titleDone=true;}
  if(kind==="summary"&&!summaryDone){summaryDone=true;body.push(p("sumhead","요약",extra));body.push(p(kind,x.value));}
  else body.push(p(kind,x.value,extra));
 }
 return head+body.join("")+"</hs:sec>";
}
function bytes64(s){return Uint8Array.from(atob(s),c=>c.charCodeAt(0));}
function b64(b){let s="";for(let i=0;i<b.length;i+=8192)s+=String.fromCharCode(...b.subarray(i,i+8192));return btoa(s);}
async function decompress(b){return new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream("gzip"))).arrayBuffer());}
async function deflate(b){return new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new CompressionStream("deflate-raw"))).arrayBuffer());}
const CRC_TABLE=Uint32Array.from({length:256},(_,i)=>{let v=i;for(let j=0;j<8;j++)v=(v&1)?0xedb88320^(v>>>1):v>>>1;return v>>>0;});
function crc(b){let c=0xffffffff;for(const v of b)c=CRC_TABLE[(c^v)&255]^(c>>>8);return (c^0xffffffff)>>>0;}
function concat(a){const b=new Uint8Array(a.reduce((n,x)=>n+x.length,0));let p=0;for(const x of a){b.set(x,p);p+=x.length;}return b;}
function header(n){const b=new Uint8Array(n);return [b,new DataView(b.buffer)];}
async function zip(entries){
 const local=[],central=[];let offset=0,clen=0;
 for(const e of entries){
  const n=ENC.encode(e.path),raw=e.bytes,mode=e.path==="mimetype"?0:8,data=mode?await deflate(raw):raw,checksum=crc(raw);
  const [l,d]=header(30);d.setUint32(0,0x04034b50,true);d.setUint16(4,20,true);d.setUint16(6,0x800,true);d.setUint16(8,mode,true);d.setUint16(12,0x21,true);d.setUint32(14,checksum,true);d.setUint32(18,data.length,true);d.setUint32(22,raw.length,true);d.setUint16(26,n.length,true);
  const [c,v]=header(46);v.setUint32(0,0x02014b50,true);v.setUint16(4,20,true);v.setUint16(6,20,true);v.setUint16(8,0x800,true);v.setUint16(10,mode,true);v.setUint16(14,0x21,true);v.setUint32(16,checksum,true);v.setUint32(20,data.length,true);v.setUint32(24,raw.length,true);v.setUint16(28,n.length,true);v.setUint32(42,offset,true);
  local.push(l,n,data);central.push(c,n);offset+=l.length+n.length+data.length;clen+=c.length+n.length;
 }
 const [end,e]=header(22);e.setUint32(0,0x06054b50,true);e.setUint16(8,entries.length,true);e.setUint16(10,entries.length,true);e.setUint32(12,clen,true);e.setUint32(16,offset,true);
 return concat([...local,...central,end]);
}
const PNG=bytes64("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+aT7cAAAAASUVORK5CYII=");
async function build(items){
 const tpl=JSON.parse(DEC.decode(await decompress(bytes64(TEMPLATE_GZ))));
 const title=items.find(x=>x.kind==="title")?.value||"";
 const entries=tpl.entries.map(e=>{
  let t=e.text;
  if(e.path==="Contents/section0.xml")t=section(items,t);
  if(e.path==="Preview/PrvText.txt")t=items.filter(x=>x.kind!=="table").map(x=>x.value).join("\n").slice(0,2000);
  if(e.path==="Contents/content.hpf")t=t.replace(/<opf:title\s*\/>/,()=>"<opf:title>"+esc(title)+"</opf:title>");
  return {path:e.path,bytes:e.blank_png?PNG:ENC.encode(t||"")};
 });
 return await zip(entries);
}
function safeFilename(s){if(typeof s!=="string"||!s.trim())return "admin-document.hwpx";let v=s.trim().replace(/\.hwpx$/i,"").replace(/[^A-Za-z0-9_-]/g,"-").replace(/-+/g,"-").replace(/^-|-$/g,"").slice(0,60);return (v||"admin-document")+".hwpx";}
const schema={type:"object",additionalProperties:false,properties:{markup:{type:"string",description:"Korean text markup. # title; > summary; □/○/-/· bullets; | table cells |; no confidential or secret material.",minLength:1,maxLength:MAX_CHARS}},required:["markup"]};
const tools=[
 {name:"validate_admin_document",description:"Inspect a supplied Korean administrative manuscript for title, summary position, headings, Unicode bullet hierarchy, table captions, consistent columns, and explanatory text. Returns deterministic findings; does not certify legal compliance.",inputSchema:schema,annotations:{title:"Validate Korean administrative manuscript",readOnlyHint:true,destructiveHint:false,idempotentHint:true,openWorldHint:false}},
 {name:"generate_hwpx",description:"Convert Korean administrative markup to a real editable HWPX document using the bundled style template. Returns a binary embedded HWPX resource and structural validation findings. No documents are stored on the server. If the client cannot expose the file, use the official site's manual generator or the bundled local converter.",inputSchema:{...schema,properties:{...schema.properties,filename:{type:"string",maxLength:70,description:"Optional ASCII output filename without path."}}},annotations:{title:"Generate editable HWPX document",readOnlyHint:true,destructiveHint:false,idempotentHint:true,openWorldHint:false}}
];
const JSONH={"content-type":"application/json; charset=utf-8","cache-control":"no-store","x-content-type-options":"nosniff"};
const reply=(o,status=200,headers={})=>new Response(JSON.stringify(o),{status,headers:{...JSONH,...headers}});
function toolFail(message){return {isError:true,content:[{type:"text",text:message+FMT}]};}
async function callTool(name,args){
 if(!args||Object.getPrototypeOf(args)!==Object.prototype)return toolFail("입력 객체가 필요합니다.");
 const allowed=name==="generate_hwpx"?["markup","filename"]:["markup"];
 if(Object.keys(args).some(k=>!allowed.includes(k)))return toolFail("허용되지 않은 입력 항목이 있습니다.");
 try{
  const items=parse(args.markup),report=validation(items);
  if(name==="validate_admin_document")return {content:[{type:"text",text:JSON.stringify(report)}],structuredContent:report};
  if(name!=="generate_hwpx")return toolFail("지원하지 않는 도구입니다.");
  const file=await build(items),filename=safeFilename(args.filename),info={filename,mime_type:MIME,byte_size:file.length,validation:report};
  return {content:[{type:"text",text:JSON.stringify(info)},{type:"resource",resource:{uri:"urn:hwpx:"+filename,mimeType:MIME,blob:b64(file)}}],structuredContent:info};
 }catch(e){return toolFail(e instanceof Error?e.message:"입력 처리에 실패했습니다.");}
}
async function readJson(req){
 const n=Number(req.headers.get("content-length")||0);if(n>MAX_BODY)throw new Error("요청 크기 제한을 초과했습니다.");
 const reader=req.body?.getReader();if(!reader)throw new Error("요청 본문이 없습니다.");
 let parts=[],size=0;while(true){const {value,done}=await reader.read();if(done)break;size+=value.length;if(size>MAX_BODY){await reader.cancel();throw new Error("요청 크기 제한을 초과했습니다.");}parts.push(value);}
 return JSON.parse(DEC.decode(concat(parts)));
}
function originAllowed(req){const o=req.headers.get("origin");if(!o)return true;try{const u=new URL(o);return u.origin===new URL(req.url).origin||(u.protocol==="https:"&&["chatgpt.com","www.chatgpt.com","platform.openai.com"].includes(u.hostname));}catch{return false;}}
const SERVER_INFO={name:"hwpx-admin-doc",version:VERSION};
async function mcp(req){
 if(req.method==="GET"||req.method==="DELETE")return new Response(null,{status:405,headers:{allow:"POST, OPTIONS"}});
 if(req.method!=="POST")return reply({error:"Method not allowed"},405);
 if(!originAllowed(req))return reply({error:"Origin not allowed"},403);
 if(!req.headers.get("content-type")?.toLowerCase().includes("application/json"))return reply({error:"Expected application/json"},415);
 let j;try{j=await readJson(req);}catch{return reply({jsonrpc:"2.0",id:null,error:{code:-32700,message:"Invalid or oversized JSON request"}},400);}
 if(!j||Array.isArray(j)||typeof j!=="object"||j.jsonrpc!=="2.0"||typeof j.method!=="string")return reply({jsonrpc:"2.0",id:j?.id??null,error:{code:-32600,message:"Invalid Request"}},400);
 const hasId=Object.prototype.hasOwnProperty.call(j,"id");
 if(!hasId)return new Response(null,{status:202,headers:{"cache-control":"no-store"}});
 const result=x=>reply({jsonrpc:"2.0",id:j.id,result:x});
 const fail=(code,message)=>reply({jsonrpc:"2.0",id:j.id,error:{code,message}});
 const pv=j.params?._meta?.["io.modelcontextprotocol/protocolVersion"]||req.headers.get("MCP-Protocol-Version");
 const meta=pv=== "2026-07-28"?{_meta:{"io.modelcontextprotocol/serverInfo":SERVER_INFO}}:{};
 switch(j.method){
  case "initialize":return result({protocolVersion:["2025-03-26","2025-06-18","2025-11-25"].includes(j.params?.protocolVersion)?j.params.protocolVersion:"2025-11-25",capabilities:{tools:{listChanged:false}},serverInfo:SERVER_INFO,instructions:"Use markup provided or authorized by the user; do not submit confidential data. No persistence."});
  case "ping":return result(meta);
  case "tools/list":return result({tools,...meta});
  case "tools/call":{if(!tools.some(t=>t.name===j.params?.name))return fail(-32602,"Unknown tool");return result({...await callTool(j.params.name,j.params.arguments||{}),...meta});}
  case "resources/list":return result({resources:[],...meta});
  case "resources/templates/list":return result({resourceTemplates:[],...meta});
  case "prompts/list":return result({prompts:[],...meta});
  default:return fail(-32601,"Method not found");
 }
}
const SAMPLE="# 공공기관 데이터 교육계획(안)\n> 가상 기관 직원 20명의 데이터 활용 역량을 강화할 계획임.\n□ 교육 개요\n○ 교육은 60분간 진행함.\n< 교육 일정 >\n| 시간 | 내용 |\n|---|---|\n| 20분 | 자료 정리 |\n| 40분 | 분석 실습 |\n○ 위 표의 교육은 두 과정으로 구성함.";
const PAGE='<!doctype html><html lang="ko"><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>HWPX Admin Doc</title><style>body{font:16px system-ui,sans-serif;background:#f2f5fa;color:#1a2a44;margin:0}main{max-width:850px;margin:42px auto;padding:25px;background:white;border:1px solid #dce4ef;border-radius:14px}h1{margin:0;color:#204b92}p{line-height:1.6}textarea{box-sizing:border-box;width:100%;height:280px;padding:14px;font:15px monospace;border:1px solid #a3b2c7;border-radius:7px}button{background:#204b92;color:white;border:0;padding:11px 16px;margin:10px 6px 10px 0;border-radius:6px;cursor:pointer}button.secondary{background:#e8eef8;color:#204b92}pre{white-space:pre-wrap;word-break:break-word;background:#f4f6fa;padding:14px;border-radius:8px}a{color:#204b92}small{color:#52627a}</style><main><h1>HWPX Admin Doc</h1><p>행정문서 원고를 검증하고 편집 가능한 한글 HWPX 파일로 변환합니다. 실제 공문·개인정보·비밀정보 대신 공개 가능하거나 가상 자료만 입력하세요. 입력 내용은 변환 요청 처리를 위해 Cloudflare Worker로 전송되며 문서 저장 기능은 제공하지 않습니다.</p><label for="markup">원고 (제목·요약·항목·단순 표)</label><textarea id="markup" maxlength="24000"></textarea><div><button id="generate">HWPX 다운로드</button><button class="secondary" id="validate">문서 구조 검증</button><button class="secondary" id="sample">가상 예시</button></div><pre id="status" aria-live="polite">원고 입력 후 기능을 선택하세요.</pre><p><small>MCP: /mcp · v'+VERSION+' · 독립 개발 도구. 규정과 사실관계의 최종 확인이 필요합니다.</small></p><a href="https://github.com/joongkyoonlee/hwpx-admin-doc/blob/main/PRIVACY.md">개인정보처리방침</a> · <a href="https://github.com/joongkyoonlee/hwpx-admin-doc/blob/main/SUPPORT.md">기술 지원</a></main><script>const m=document.getElementById("markup"),s=document.getElementById("status");document.getElementById("sample").onclick=()=>{m.value='+JSON.stringify(SAMPLE)+';s.textContent="가상 예시를 불러왔습니다."};async function act(path){s.textContent="처리 중…";try{const r=await fetch(path,{method:"POST",headers:{"content-type":"application/json"},body:JSON.stringify({markup:m.value})});if(!r.ok){const j=await r.json();throw new Error(j.error||"처리 실패")}if(path==="/download"){const b=await r.blob();const url=URL.createObjectURL(b),a=document.createElement("a");a.href=url;a.download="admin-document.hwpx";a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);s.textContent="HWPX 파일을 생성했습니다. 한글 편집기로 열어 최종 서식을 확인하세요."}else{const j=await r.json();s.textContent=JSON.stringify(j,null,2)}}catch(e){s.textContent=e.message}}document.getElementById("generate").onclick=()=>act("/download");document.getElementById("validate").onclick=()=>act("/validate");</script>';
export default {async fetch(req,env={}){
 try{
  const u=new URL(req.url),path=u.pathname;
  if(req.method==="OPTIONS"){if(!originAllowed(req))return reply({error:"Origin not allowed"},403);return new Response(null,{status:204,headers:{"access-control-allow-origin":req.headers.get("origin")||u.origin,"access-control-allow-methods":"POST, GET, OPTIONS","access-control-allow-headers":"content-type, mcp-protocol-version","vary":"Origin","cache-control":"no-store"}});}
  if(path==="/mcp")return mcp(req);
  if(path==="/health"&&req.method==="GET")return reply({status:"ok",service:"hwpx-admin-doc-mcp",version:VERSION,tools:tools.map(x=>x.name)});
  if(path==="/.well-known/openai-apps-challenge"&&req.method==="GET"&&typeof env.OPENAI_DOMAIN_CHALLENGE==="string"&&env.OPENAI_DOMAIN_CHALLENGE)return new Response(env.OPENAI_DOMAIN_CHALLENGE,{headers:{"content-type":"text/plain","cache-control":"no-store"}});
  if(path==="/"&&req.method==="GET")return new Response(PAGE,{headers:{"content-type":"text/html; charset=utf-8","cache-control":"no-store","x-content-type-options":"nosniff","referrer-policy":"no-referrer","content-security-policy":"default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; connect-src 'self'; base-uri 'none'; frame-ancestors 'none'"}});
  if(["/validate","/download"].includes(path)&&req.method==="POST"){
   if(!originAllowed(req))return reply({error:"Origin not allowed"},403);
   if(!req.headers.get("content-type")?.includes("application/json"))return reply({error:"Expected application/json"},415);
   try{const j=await readJson(req),items=parse(j?.markup);if(path==="/validate")return reply(validation(items));const file=await build(items);return new Response(file,{headers:{"content-type":MIME,"content-disposition":'attachment; filename="admin-document.hwpx"',"cache-control":"no-store","x-content-type-options":"nosniff"}});}catch(e){return reply({error:e.message},400);}
  }
  return reply({error:"Not found"},404);
 }catch{return reply({error:"Unexpected server error"},500);}
}};
