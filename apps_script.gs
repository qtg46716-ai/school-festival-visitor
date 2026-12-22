function doPost(e) {
  try {
    const ss = SpreadsheetApp.getActiveSpreadsheet();
    const sheet = ss.getSheets()[0];
    const data = JSON.parse(e.postData.contents);

    if (sheet.getLastRow() === 0) {
      sheet.appendRow([
        "등록일시",
        "학교",
        "학번",
        "이름",
        "연락처",
        "방문 목적",
        "등록 상태"
      ]);
    }

    sheet.appendRow([
      data.registered_at || new Date().toLocaleString("ko-KR", { timeZone: "Asia/Seoul" }),
      data.school || "",
      data.student_id || "",
      data.name || "",
      data.phone || "",
      data.purpose || "",
      data.status || "등록완료"
    ]);

    return ContentService
      .createTextOutput(JSON.stringify({ ok: true }))
      .setMimeType(ContentService.MimeType.JSON);
  } catch (err) {
    return ContentService
      .createTextOutput(JSON.stringify({ ok: false, error: err.message }))
      .setMimeType(ContentService.MimeType.JSON);
  }
}
