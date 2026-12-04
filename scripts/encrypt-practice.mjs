// 실습 자료 원문을 비밀번호로 암호화해 practice/index.html 의 PAYLOAD 블록에 넣는다 — 원문·비밀번호는 이 공개 저장소에 남기지 않는다
//
//   node scripts/encrypt-practice.mjs <원문.html> [practice/index.html]
//     → 터미널에서 비밀번호를 두 번 묻는다(화면에 안 보임). 명령 기록에 비밀번호가 남지 않는 이 방법을 권한다.
//   PRACTICE_PW='비밀번호' node scripts/encrypt-practice.mjs …
//     → 터미널이 없는 자동 실행용. 셸 기록·작업 기록에 비밀번호가 남을 수 있다.
//
// 원문은 비공개 브릿지 저장소 docs/practice-src/practice.html 에 있다.
// 암호: 비밀번호 → PBKDF2-SHA256(60만 번) → AES-256-GCM. 브라우저의 Web Crypto 로 같은 순서로 푼다.
// 비밀번호를 바꾸거나 원문을 고치면 이 스크립트를 다시 돌려 practice/index.html 만 커밋한다.
// 비밀번호를 바꿔도 git 이력의 옛 암호문은 옛 비밀번호로 계속 열린다. 바꿀 거라면 push 전에 바꾼다.
// 비밀번호는 앞뒤 빈칸을 뗀다(페이지도 같은 방식으로 뗀다).
import { readFileSync, writeFileSync } from 'node:fs';
import { randomBytes, pbkdf2Sync, createCipheriv, createDecipheriv } from 'node:crypto';

const [src, out = 'practice/index.html'] = process.argv.slice(2);
if (!src) {
  console.error('사용법: node scripts/encrypt-practice.mjs <원문.html> [practice/index.html]');
  process.exit(1);
}

// 터미널에서 글자를 보여 주지 않고 한 줄 읽는다
function askHidden(q) {
  return new Promise((resolve) => {
    const tin = process.stdin;
    process.stdout.write(q);
    tin.setRawMode(true); tin.resume(); tin.setEncoding('utf8');
    let s = '';
    const on = (chunk) => {
      for (const ch of chunk) {
        if (ch === '\r' || ch === '\n') { tin.setRawMode(false); tin.pause(); tin.off('data', on); process.stdout.write('\n'); resolve(s); return; }
        if (ch === '\u0003') { process.stdout.write('\n'); process.exit(130); }   // Ctrl+C
        if (ch === '\u007f' || ch === '\b') { s = s.slice(0, -1); continue; }
        s += ch;
      }
    };
    tin.on('data', on);
  });
}

let pw = process.env.PRACTICE_PW;
if (!pw) {
  if (!process.stdin.isTTY) { console.error('비밀번호를 물을 터미널이 없습니다. PRACTICE_PW 환경 변수로 넘겨 주세요.'); process.exit(1); }
  const a = await askHidden('비밀번호(화면에 보이지 않습니다): ');
  const b = await askHidden('한 번 더: ');
  if (a !== b) { console.error('두 번 넣은 비밀번호가 다릅니다. 처음부터 다시 해 주세요.'); process.exit(1); }
  pw = a;
}
pw = pw.trim();
if (!pw) { console.error('비밀번호가 비어 있습니다.'); process.exit(1); }

const plain = readFileSync(src, 'utf8').replace(/^\s*<!--[\s\S]*?-->\s*/, '');   // 머리 설명 주석은 빼고 넣는다
const ITER = 600000;
const salt = randomBytes(16);
const iv = randomBytes(12);
const key = pbkdf2Sync(Buffer.from(pw, 'utf8'), salt, ITER, 32, 'sha256');
const c = createCipheriv('aes-256-gcm', key, iv);
const ct = Buffer.concat([c.update(plain, 'utf8'), c.final(), c.getAuthTag()]);   // Web Crypto 는 끝에 인증 꼬리표가 붙은 꼴을 받는다

// 되풀이 확인 — 같은 비밀번호로 풀어 원문과 같은지
const d = createDecipheriv('aes-256-gcm', key, iv);
d.setAuthTag(ct.subarray(ct.length - 16));
const back = Buffer.concat([d.update(ct.subarray(0, ct.length - 16)), d.final()]).toString('utf8');
if (back !== plain) { console.error('암호화 확인 실패'); process.exit(1); }

const json = JSON.stringify({ v: 1, iter: ITER, salt: salt.toString('base64'), iv: iv.toString('base64'), ct: ct.toString('base64') });
const page = readFileSync(out, 'utf8');
const B = '<!-- PAYLOAD:BEGIN';
const E = '<!-- PAYLOAD:END -->';
const i = page.indexOf(B);
const j = page.indexOf(E);
if (i < 0 || j < i) { console.error(`${out} 에서 PAYLOAD 표시를 찾지 못했습니다`); process.exit(1); }
const block = '<!-- PAYLOAD:BEGIN — scripts/encrypt-practice.mjs 가 넣는 암호문. 직접 고치지 않는다 -->\n'
  + '  <script type="application/json" id="prPayload">' + json + '</script>\n';
writeFileSync(out, page.slice(0, i) + block + page.slice(j));
console.log(`암호화 완료 — 원문 ${plain.length}자 → 암호문 ${ct.length}바이트 → ${out}`);
