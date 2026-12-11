/**
 * ============================================================
 *  بک‌اند همگام‌سازی «صندوق ساختمان» — Google Apps Script
 * ============================================================
 *  این کد یک سرور بسیار ساده می‌سازد که فایل JSON داده‌های برنامه
 *  را نگه می‌دارد و دو گوشی (مدیر و همکار) آن را خوانده/نوشته و
 *  روی گوشی خودشان ادغام می‌کنند.
 *
 *  راه‌اندازی (کمتر از ۵ دقیقه):
 *  ۱) به script.google.com بروید و «New project» بزنید.
 *  ۲) همه کد پیش‌فرض را پاک کنید و کل این فایل را جای آن پیست کنید.
 *  ۳) دکمه Deploy → New deployment → نوع: Web app
 *       - Execute as: Me
 *       - Who has access: Anyone
 *     بزنید و مجوزها را تأیید کنید (اخطار «unverified» را با
 *     Advanced → Go to ... رد کنید).
 *  ۴) آدرسی که به /exec ختم می‌شود را کپی کنید — همان «لینک Web App»
 *     در تنظیمات برنامه هر دو گوشی است.
 *
 *  نکته امنیتی: داده‌ها با «رمز مشترک» که خودتان در برنامه وارد
 *  می‌کنید محافظت می‌شوند؛ اولین نفری که ذخیره کند، آن رمز ثبت
 *  می‌شود و بعد از آن رمز اشتباه رد می‌شود.
 * ============================================================
 */

var PROP_ID = 'bf_sheet_id';
var PROP_PASS = 'bf_passphrase';

function doGet(e) {
  return handle(function(pass) {
    checkPass(pass, false);
    var ss = getSheet();
    var data = null;
    if (ss) {
      var v = ss.getRange('A1').getValue();
      data = v ? String(v) : null;
    }
    return { ok: true, data: data };
  }, e);
}

function doPost(e) {
  return handle(function() {
    var body = {};
    try { body = JSON.parse(e.postData.contents); } catch (err) { throw new Error('bad request'); }
    checkPass(body.pass, true);
    if (typeof body.data !== 'string' || body.data.length < 2) throw new Error('داده نامعتبر است');
    var ss = getSheet(true);
    ss.getRange('A1').setValue(body.data);
    return { ok: true };
  }, e);
}

/* ---------- ابزارها ---------- */

function handle(fn, e) {
  var out;
  try {
    out = fn(e);
  } catch (err) {
    out = { ok: false, error: String(err && err.message || err) };
  }
  return ContentService
    .createTextOutput(JSON.stringify(out))
    .setMimeType(ContentService.MimeType.TEXT); // text/plain تا CORS ساده بماند
}

function checkPass(pass, isWrite) {
  var saved = PropertiesService.getScriptProperties().getProperty(PROP_PASS);
  if (!saved) {
    if (isWrite && pass) {
      PropertiesService.getScriptProperties().setProperty(PROP_PASS, String(pass));
    }
    return;
  }
  if (String(pass || '') !== saved) throw new Error('رمز مشترک نادرست است');
}

function getSheet(createIfNeeded) {
  var props = PropertiesService.getScriptProperties();
  var id = props.getProperty(PROP_ID);
  if (id) {
    try { return SpreadsheetApp.openById(id).getSheets()[0]; } catch (err) { /* می‌سازیم */ }
  }
  if (!createIfNeeded) return null;
  var ss = SpreadsheetApp.create('block-fund-sync-data');
  props.setProperty(PROP_ID, ss.getId());
  var sheet = ss.getSheets()[0];
  sheet.setName('data');
  return sheet;
}
