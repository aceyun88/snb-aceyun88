// 소셜앤비즈 강사진 모집 지원서(5구역 15문항, 로그인 없이 작성)를 박사님 구글 계정에 한 번에 만드는 Apps Script
//
// 쓰는 법: script.new 에 이 파일 전체를 붙여 넣고 → 저장 → 함수 createInstructorRecruitForm 실행 → 권한 허용(박사님)
// 결과: 새 폼 + 응답 시트 + 9월 「강사진 등록 양식」 응답 마감(새 지원서 안내 문구). 주소는 실행 로그에 나온다.
// 기준: snb-k-bridge/docs/intents/instructor-recruit/intent.md (박사님 승인 2026-12-07 「권장안대로」)
// 폼 표준(docs/forms-standard.md): 이메일 주소 수집 안 함 · 응답 1회 제한 끔 · 파일 업로드 문항 없음 → 로그인 요구 없음

const CONTACT = 'aceyun88@gmail.com';
const PRIVACY_URL = 'https://socialnbiz.com/privacy.html';
const OLD_FORM_ID = '1jtqNiMjFjlZuMoVdJQiGBZgFfmS5AktbeX3nbxfVKO0'; // 2026-09-03 「소셜앤비즈 강사진 등록 양식」

function createInstructorRecruitForm() {
  const form = FormApp.create('소셜앤비즈 강사진 모집 지원서');
  form.setDescription([
    '소셜앤비즈(대표 윤성임 박사)와 함께 생성형 AI 교육을 할 강사님을 모십니다.',
    '',
    '· 모집 분야: 생성형 AI 활용 교육 — AI 기본·프롬프트·마케팅·홍보·문서·행정·도구 활용·판별·안전',
    '· 진행: 지원서 검토 → 개별 연락(통화·미팅) → 강사진 등록 → 홈페이지 강사진 소개 게시',
    '· 작성 시간: 약 5분 · 구글 로그인 없이 쓸 수 있습니다.',
    '· 연락처(전화·이메일)는 홈페이지에 싣지 않습니다.',
    '',
    '문의: ' + CONTACT
  ].join('\n'));
  form.setCollectEmail(false);
  form.setLimitOneResponsePerUser(false);
  form.setAllowResponseEdits(false);
  form.setProgressBar(true);
  form.setShowLinkToRespondAgain(false);
  form.setConfirmationMessage(
    '지원서를 잘 받았습니다. 함께하고자 해 주셔서 감사합니다. ' +
    '사진을 아직 보내지 않으셨다면 ' + CONTACT + '으로 제목 「강사 지원 사진 – 성함」으로 보내 주세요. ' +
    '검토한 뒤 2주 안에 연락드리겠습니다. — 소셜앤비즈 윤성임 드림'
  );

  const maxLen = (n, msg) => FormApp.createTextValidation().setHelpText(msg).requireTextLengthLessThanOrEqualTo(n).build();
  const maxLenPara = (n, msg) => FormApp.createParagraphTextValidation().setHelpText(msg).requireTextLengthLessThanOrEqualTo(n).build();
  const isUrl = FormApp.createTextValidation().setHelpText('https:// 로 시작하는 주소를 넣어 주세요.').requireTextIsUrl().build();

  // 구역 1 — 연락처
  form.addSectionHeaderItem()
    .setTitle('1. 연락처 — 홈페이지에 싣지 않습니다')
    .setHelpText('검토 결과 안내와 강의 협업 연락에만 씁니다.');
  form.addTextItem().setTitle('성함').setRequired(true)
    .setHelpText('홈페이지에 실릴 이름 그대로 적어 주세요. 예: 홍길동')
    .setValidation(maxLen(20, '20자 이내로 적어 주세요.'));
  form.addTextItem().setTitle('휴대전화').setRequired(true)
    .setHelpText('예: 010-1234-5678')
    .setValidation(FormApp.createTextValidation()
      .setHelpText('휴대전화 번호 형식으로 적어 주세요. 예: 010-1234-5678')
      .requireTextMatchesPattern('^01[016789][- ]?[0-9]{3,4}[- ]?[0-9]{4}$').build());
  form.addTextItem().setTitle('이메일').setRequired(true)
    .setHelpText('결과 안내와 사진 요청에 씁니다. 예: hong@gmail.com')
    .setValidation(FormApp.createTextValidation().setHelpText('이메일 주소 형식으로 적어 주세요.').requireTextIsEmail().build());

  // 구역 2 — 홈페이지 강사 카드에 보일 정보
  form.addPageBreakItem()
    .setTitle('2. 홈페이지 강사 카드에 보일 정보')
    .setHelpText('선정되고 게시에 동의하시면 아래 내용이 홈페이지 강사진 카드에 실립니다.');
  form.addTextItem().setTitle('대표 직함 한 가지')
    .setHelpText('이름 옆에 작게 표시됩니다. 없으면 비워 두셔도 됩니다. 예: 경영학박사 / ○○연구소 대표')
    .setValidation(maxLen(20, '20자 이내로 적어 주세요.'));
  form.addParagraphTextItem().setTitle('경력 5줄').setRequired(true)
    .setHelpText([
      '한 줄에 하나씩, 최근·대표 경력부터 5줄까지, 줄마다 25자 이내(띄어쓰기 포함)로 적어 주세요.',
      '카드에는 위 3줄이 보이고, 5줄 전체는 기관 제안서의 강사 소개에 씁니다.',
      '예:',
      '○○대학교 경영학과 겸임교수',
      '△△연구소 AI교육센터장',
      '前 □□전자 마케팅팀장',
      '『AI로 일하는 법』 저자',
      '공공기관·기업 AI 강의 300회'
    ].join('\n'))
    .setValidation(maxLenPara(150, '전체 150자 이내(5줄, 줄마다 25자 안팎)로 줄여 주세요.'));
  form.addTextItem().setTitle('주요 강의 분야').setRequired(true)
    .setHelpText('3~5개를 쉼표로 구분해 주세요. 하나에 12자 이내, 카드에 칩으로 보입니다. 예: 생성형 AI 실무, 업무 자동화, 소상공인 마케팅')
    .setValidation(maxLen(70, '전체 70자 이내로 적어 주세요.'));
  form.addTextItem().setTitle('대표 SNS·홈페이지 주소')
    .setHelpText('카드의 「소개 더 보기」로 연결됩니다. https:// 로 시작하는 주소 하나. 예: https://blog.naver.com/hong')
    .setValidation(isUrl);
  form.addParagraphTextItem().setTitle('다른 채널 주소')
    .setHelpText('유튜브·인스타그램·링크드인 등, 한 줄에 하나씩 최대 3개')
    .setValidation(maxLenPara(300, '300자 이내로 적어 주세요.'));

  // 구역 3 — 강의 활동(연결 판단용)
  form.addPageBreakItem()
    .setTitle('3. 강의 활동 — 홈페이지에 싣지 않습니다')
    .setHelpText('기관 요청과 강사님을 연결할 때 참고합니다.');
  form.addCheckboxItem().setTitle('주로 가르치는 대상').setRequired(true)
    .setHelpText('해당하는 것을 모두 골라 주세요.')
    .setChoiceValues(['신중년·시니어', '소상공인', '1인 기업', '직장인·기업 실무', '교수자·강사', '청소년·대학생'])
    .showOtherOption(true);
  form.addCheckboxItem().setTitle('강의 방식')
    .setChoiceValues(['대면 출강', '온라인 실시간', '녹화 강의']);
  form.addTextItem().setTitle('출강 가능 지역')
    .setHelpText('예: 서울·경기 전 지역, 대전·세종');
  form.addTextItem().setTitle('대표 강의 자료·영상 링크')
    .setHelpText('강의 모습이나 자료를 볼 수 있는 주소. 예: 유튜브 강의 영상')
    .setValidation(isUrl);

  // 구역 4 — 프로필 사진(파일 업로드 문항은 로그인을 요구하므로 쓰지 않는다)
  form.addPageBreakItem()
    .setTitle('4. 프로필 사진')
    .setHelpText([
      '사진 규격',
      '· 세로 사진(가로:세로 3:4에 가까운 것)',
      '· 긴 변 1,200픽셀 이상 권장, 최소 600×800 · JPG 또는 PNG, 10MB 이하',
      '· 가슴 위 상반신, 얼굴 정면, 얼굴이 사진 위쪽 3분의 1 지점',
      '· 단색이나 흐린 배경 · 최근 2년 이내, 혼자 나온 사진(단체 사진에서 잘라낸 것 X)',
      '· 선글라스·모자·강한 필터 X · 본인이 쓸 권리가 있는 사진(스튜디오 사진은 촬영자 동의)',
      '휴대폰 원본 그대로 보내 주셔도 됩니다. 홈페이지 카드 규격(600×800)에 맞춰 저희가 자릅니다.'
    ].join('\n'));
  form.addTextItem().setTitle('사진 링크')
    .setHelpText('구글 드라이브·네이버 MYBOX 공유 링크(링크가 있는 누구나 보기). 링크가 어려우시면 비워 두고, 제출 뒤 ' +
      CONTACT + '으로 제목 「강사 지원 사진 – 성함」으로 사진 파일을 보내 주세요.')
    .setValidation(isUrl);

  // 구역 5 — 개인정보 동의(개인정보 보호법 제15조 제2항 네 가지 고지)
  form.addPageBreakItem()
    .setTitle('5. 개인정보 동의')
    .setHelpText('개인정보처리방침: ' + PRIVACY_URL);
  form.addCheckboxItem().setTitle('개인정보 수집·이용 동의').setRequired(true)
    .setHelpText([
      '① 목적: 강사 지원 검토, 결과 안내, 강의 협업 연락',
      '② 항목: 이 지원서에 적은 내용과 사진',
      '③ 보유 기간: 선정되지 않은 경우 결과 안내 뒤 6개월 안에 삭제, 선정된 경우 강사진 활동이 끝나거나 본인이 요청할 때까지',
      '④ 동의하지 않을 수 있으며, 이 경우 지원서를 검토할 수 없습니다.'
    ].join('\n'))
    .setChoiceValues(['동의합니다']);
  form.addMultipleChoiceItem().setTitle('홈페이지 강사진 게시 동의').setRequired(true)
    .setHelpText('선정되면 성함·대표 직함·경력(위 3줄)·주요 강의 분야·대표 SNS 주소·사진을 홈페이지 강사진 소개에 게시합니다. ' +
      '연락처는 게시하지 않습니다. 게시는 언제든 내릴 수 있습니다.')
    .setChoiceValues(['동의합니다', '동의하지 않습니다 — 게시 없이 강사진 명단에만 등록']);

  // 응답 시트(대장 겸 백업)
  const ss = SpreadsheetApp.create('소셜앤비즈 강사진 모집 지원서 (응답)');
  form.setDestination(FormApp.DestinationType.SPREADSHEET, ss.getId());

  // 9월 양식 보관 — 응답을 닫고 새 지원서로 안내(받은 응답은 그대로 남는다)
  let oldNote = '9월 양식: 변경 없음';
  try {
    FormApp.openById(OLD_FORM_ID)
      .setAcceptingResponses(false)
      .setCustomClosedFormMessage('강사진 지원은 새 지원서로 받습니다: ' + form.getPublishedUrl());
    oldNote = '9월 양식: 응답 마감 + 새 지원서 안내';
  } catch (e) {
    oldNote = '9월 양식: 열지 못함(' + e.message + ')';
  }

  Logger.log('폼 ID: ' + form.getId());
  Logger.log('편집 주소: ' + form.getEditUrl());
  Logger.log('응답 주소(홈페이지 단추에 넣을 것): ' + form.getPublishedUrl());
  Logger.log('응답 시트: ' + ss.getUrl());
  Logger.log(oldNote);
  Logger.log('남은 일(박사님): 편집 화면에서 내용 확인 → 오른쪽 위 「게시」 → 응답 탭 ⋮ 「새 응답에 대한 이메일 알림 받기」');
}
