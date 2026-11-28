/**
 * Google Apps Script Backend for English Literature (english-lit)
 * Target Spreadsheet ID: 151w8FYpz6JH9Gqfs5NSTEKEZNAomlZjWBg3uFP3bmOA
 *
 * Deploy as Web App:
 *   Execute as: Me
 *   Who has access: Anyone
 */

var SPREADSHEET_ID = '151w8FYpz6JH9Gqfs5NSTEKEZNAomlZjWBg3uFP3bmOA';
var MEMBERS_SHEET = 'Members';
var QUIZ_SHEET = 'QuizHistory';

var MEMBER_HEADERS = [
  'Email',
  'Email Verified',
  'Verification Code',
  'Password Hash',
  'Name',
  'Date of Birth',
  'City',
  'Country',
  'Total XP',
  'XP A1',
  'Rank A1',
  'XP A2',
  'Rank A2',
  'XP B1',
  'Rank B1',
  'XP B2',
  'Rank B2',
  'XP Unabridged',
  'Rank Unabridged',
  'Completed Books',
  'Completed Chapters',
  'Difficult Vocab',
  'Mastered Vocab',
  'Created At',
  'Updated At'
];

function getOrCreateSheet(name, headers) {
  var ss = SpreadsheetApp.openById(SPREADSHEET_ID);
  var sheet = ss.getSheetByName(name);
  if (!sheet) {
    sheet = ss.insertSheet(name);
    sheet.appendRow(headers);
    sheet.getRange(1, 1, 1, headers.length).setFontWeight('bold');
  } else if (sheet.getLastRow() === 0) {
    sheet.appendRow(headers);
    sheet.getRange(1, 1, 1, headers.length).setFontWeight('bold');
  }
  return sheet;
}

function hashPassword(password, email) {
  var raw = Utilities.computeDigest(
    Utilities.DigestAlgorithm.SHA_256,
    email.toLowerCase().trim() + '::' + password
  );
  return raw
    .map(function (b) {
      var v = (b < 0 ? b + 256 : b).toString(16);
      return v.length === 1 ? '0' + v : v;
    })
    .join('');
}

function findMemberRow(sheet, email) {
  var lastRow = sheet.getLastRow();
  if (lastRow < 2) return -1;
  var emails = sheet.getRange(2, 1, lastRow - 1, 1).getValues();
  var target = email.toLowerCase().trim();
  for (var i = 0; i < emails.length; i++) {
    if (String(emails[i][0]).toLowerCase().trim() === target) {
      return i + 2;
    }
  }
  return -1;
}

function rowToMember(row) {
  return {
    email: row[0],
    emailVerified: row[1] === true || String(row[1]).toUpperCase() === 'TRUE',
    name: row[4],
    dob: row[5],
    city: row[6],
    country: row[7],
    totalXp: Number(row[8]) || 0,
    xpByLevel: {
      A1: Number(row[9]) || 0,
      A2: Number(row[11]) || 0,
      B1: Number(row[13]) || 0,
      B2: Number(row[15]) || 0,
      Unabridged: Number(row[17]) || 0
    },
    ranksByLevel: {
      A1: row[10] || 'First Steps',
      A2: row[12] || 'Novice Reader',
      B1: row[14] || 'Apprentice',
      B2: row[16] || 'Analyst',
      Unabridged: row[18] || 'Initiate'
    },
    completedBooks: safeParseJson(row[19], []),
    completedChapters: safeParseJson(row[20], []),
    difficultVocab: safeParseJson(row[21], []),
    masteredVocab: safeParseJson(row[22], [])
  };
}

function safeParseJson(val, fallback) {
  try {
    return val ? JSON.parse(val) : fallback;
  } catch (e) {
    return fallback;
  }
}

function jsonResponse(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(
    ContentService.MimeType.JSON
  );
}

function doGet(e) {
  var action = (e && e.parameter && e.parameter.action) || 'ping';
  if (action === 'leaderboard') {
    var sheet = getOrCreateSheet(MEMBERS_SHEET, MEMBER_HEADERS);
    var lastRow = sheet.getLastRow();
    var leaders = [];
    if (lastRow >= 2) {
      var rows = sheet.getRange(2, 1, lastRow - 1, MEMBER_HEADERS.length).getValues();
      rows.forEach(function (r) {
        if (r[1] === true || String(r[1]).toUpperCase() === 'TRUE') {
          leaders.push({
            name: r[4],
            country: r[7],
            totalXp: Number(r[8]) || 0,
            ranksByLevel: {
              A1: r[10] || 'First Steps',
              A2: r[12] || 'Novice Reader',
              B1: r[14] || 'Apprentice',
              B2: r[16] || 'Analyst',
              Unabridged: r[18] || 'Initiate'
            }
          });
        }
      });
      leaders.sort(function (a, b) {
        return b.totalXp - a.totalXp;
      });
    }
    return jsonResponse({ ok: true, leaderboard: leaders.slice(0, 20) });
  }
  return jsonResponse({ ok: true, status: 'English Literature GAS API active' });
}

function doPost(e) {
  try {
    var body = JSON.parse(e.postData.contents);
    var action = body.action;
    var sheet = getOrCreateSheet(MEMBERS_SHEET, MEMBER_HEADERS);

    if (action === 'signup') {
      var email = String(body.email || '').toLowerCase().trim();
      var password = String(body.password || '');
      if (!email || !password || !body.name) {
        return jsonResponse({ ok: false, error: 'Email, password, and name are required.' });
      }
      var existingRow = findMemberRow(sheet, email);
      if (existingRow !== -1) {
        var isVer = sheet.getRange(existingRow, 2).getValue();
        if (isVer === true || String(isVer).toUpperCase() === 'TRUE') {
          return jsonResponse({ ok: false, error: 'Email is already registered and verified.' });
        }
      }

      var code = String(Math.floor(100000 + Math.random() * 900000));
      var now = new Date().toISOString();
      var pwHash = hashPassword(password, email);

      var newRow = [
        email,
        false,
        code,
        pwHash,
        body.name || '',
        body.dob || '',
        body.city || '',
        body.country || '',
        0,
        0,
        'First Steps',
        0,
        'Novice Reader',
        0,
        'Apprentice',
        0,
        'Analyst',
        0,
        'Initiate',
        '[]',
        '[]',
        '[]',
        '[]',
        now,
        now
      ];

      if (existingRow !== -1) {
        sheet.getRange(existingRow, 1, 1, MEMBER_HEADERS.length).setValues([newRow]);
      } else {
        sheet.appendRow(newRow);
      }

      MailApp.sendEmail({
        to: email,
        subject: 'English Literature — Email Verification Code',
        body:
          'Hello ' +
          (body.name || 'Reader') +
          ',\n\nYour email verification code is: ' +
          code +
          '\n\nEnter this code on the English Literature website to activate your membership.\n'
      });

      return jsonResponse({ ok: true, message: 'Verification code sent to ' + email });
    }

    if (action === 'verifyEmail') {
      var email = String(body.email || '').toLowerCase().trim();
      var code = String(body.code || '').trim();
      var rowIdx = findMemberRow(sheet, email);
      if (rowIdx === -1) {
        return jsonResponse({ ok: false, error: 'Account not found.' });
      }
      var row = sheet.getRange(rowIdx, 1, 1, MEMBER_HEADERS.length).getValues()[0];
      if (String(row[2]).trim() !== code) {
        return jsonResponse({ ok: false, error: 'Invalid verification code.' });
      }
      sheet.getRange(rowIdx, 2).setValue(true);
      sheet.getRange(rowIdx, 3).setValue('VERIFIED');
      sheet.getRange(rowIdx, 23).setValue(new Date().toISOString());
      row[1] = true;
      return jsonResponse({ ok: true, member: rowToMember(row) });
    }

    if (action === 'signin') {
      var email = String(body.email || '').toLowerCase().trim();
      var password = String(body.password || '');
      var rowIdx = findMemberRow(sheet, email);
      if (rowIdx === -1) {
        return jsonResponse({ ok: false, error: 'Email not found.' });
      }
      var row = sheet.getRange(rowIdx, 1, 1, MEMBER_HEADERS.length).getValues()[0];
      if (row[3] !== hashPassword(password, email)) {
        return jsonResponse({ ok: false, error: 'Incorrect password.' });
      }
      if (!(row[1] === true || String(row[1]).toUpperCase() === 'TRUE')) {
        return jsonResponse({ ok: false, error: 'Email is not verified yet.', needsVerification: true });
      }
      return jsonResponse({ ok: true, member: rowToMember(row) });
    }

    if (action === 'syncProgress') {
      var email = String(body.email || '').toLowerCase().trim();
      var rowIdx = findMemberRow(sheet, email);
      if (rowIdx === -1) {
        return jsonResponse({ ok: false, error: 'Member not found.' });
      }
      var xp = body.xpByLevel || {};
      var ranks = body.ranksByLevel || {};
      var now = new Date().toISOString();

      sheet.getRange(rowIdx, 9, 1, 17).setValues([[
        Number(body.totalXp) || 0,
        Number(xp.A1) || 0,
        ranks.A1 || 'First Steps',
        Number(xp.A2) || 0,
        ranks.A2 || 'Novice Reader',
        Number(xp.B1) || 0,
        ranks.B1 || 'Apprentice',
        Number(xp.B2) || 0,
        ranks.B2 || 'Analyst',
        Number(xp.Unabridged) || 0,
        ranks.Unabridged || 'Initiate',
        JSON.stringify(body.completedBooks || []),
        JSON.stringify(body.completedChapters || []),
        JSON.stringify(body.difficultVocab || []),
        JSON.stringify(body.masteredVocab || []),
        sheet.getRange(rowIdx, 24).getValue() || now,
        now
      ]]);

      if (body.quizLog) {
        var qSheet = getOrCreateSheet(QUIZ_SHEET, [
          'Timestamp', 'Email', 'Book ID', 'Chapter ID', 'Track', 'Score', 'Max Score', 'XP Earned'
        ]);
        qSheet.appendRow([
          now,
          email,
          body.quizLog.bookId,
          body.quizLog.chapterId,
          body.quizLog.track,
          body.quizLog.score,
          body.quizLog.maxScore,
          body.quizLog.xpEarned
        ]);
      }

      return jsonResponse({ ok: true });
    }

    return jsonResponse({ ok: false, error: 'Unknown action.' });
  } catch (err) {
    return jsonResponse({ ok: false, error: String(err) });
  }
}
