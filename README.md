# The Student OS — V13 Student-friendly workspace

**Upgrade Your Student Life.** Free student workspace for semester planning, resume building, career preparation and independent learning.

Live: https://the-student-os-seven.vercel.app/

## Learning Library
- 13 subject categories and 13 expanded V5 visual books, plus 13 V12 visual revision companions, 4 new practical labs, and a clickable master learning guide.
- 97 active resource files indexed from the public [Google Drive library](https://drive.google.com/drive/folders/1FWQRGybOuUUQHQz4V_LdgfAIhqro3OAL).
- 60 complete, copyable AI prompts in seven categories (including hackathons).
- Search, type and topic filters, saved resources, and legacy direct downloads.
- Eight expanded V5 PDF workbooks (268 worked questions and challenges including repeated topics for revision). The original 127 online exercises remain available separately, with existing progress preserved.
- Git & GitHub: hands-on labs and safe troubleshooting workbook.
- Goal-based reading routes and consistent topic order: start guide, book, visual companion, practice, supporting tools.
- Practice Studio: structured questions, revealable worked answers, 22 code/query examples, self-rated understood/revision states, and workspace backup compatibility. Temporary typed attempts are not saved.

## Local development
No package installation or build is required. Run `python -m http.server 8000` from the repository root, then open http://localhost:8000/.

The library, prompt and practice assets are a verified point-in-time snapshot, not a live Drive API connection. Refresh these assets and version the service worker when the Drive catalogue changes. Newly indexed files open in Drive; existing hosted files retain their direct download paths.

## Privacy and limitations
No account or cloud sync is required. Resume, semester, applications and bookmarks are saved on the current browser. Export a private backup before switching devices or clearing storage. Password-encrypted exports do not encrypt ordinary browser storage. AI prompts must be used responsibly and outputs verified. Career guidance and resume checks are rule-based, not placement predictions.

Create. Learn. Upgrade.

## V13 interface
- Light teal/slate visual system, responsive tool finder, quick study shortcuts and clearer topic-level resource navigation.
- Saved resources route, revision quick filters and optional last-opened resource stored on this device separately from existing workspace data.
- All 97 V12 resources and existing study/career tools are retained. No account, external scripts or new dependencies.

## V13.1 reliability
- Fixed CGPA course removal, invalid or excessive credit handling and reset; interview drafts now resume the matching role and question; fixed resource filtering and new/old practice workbook deep links; improved clipboard/download fallback and save warnings.
- Workspace key unchanged. Old mock drafts migrate to the career role's first question because old versions did not store the question index.
- Test-only browser regression suite: `python tests/smoke.py` with Playwright installed.

## V15 admin account
Separate `/admin` username/password login. Production credentials are stored as a salted scrypt hash in server-only environment settings, and password changes are stored in the project-linked private Blob store. Signed short-lived HttpOnly Secure cookies, same-origin write guards, persistent login-attempt limits, and password-rotation invalidation protect admin access. The public catalogue reads sanitized content from a public read-only endpoint; private Blob data is never sent to students. No GitHub OAuth or PAT is needed. Student data stays on-device. Use the Account security section to rotate the password.

## V16 content studio
Admin can add, edit, archive and restore resources, prompts and practice exercises. Archives are reversible and preserve stable IDs and student progress. Change admin ID or password in Account security using the current password. Draft review precedes publication. Actual Google Drive files are not deleted. Public content updates on online reload.

## V17 learning progress
Resource-level self-tracking (not started, in progress, completed), topic progress dashboard, status filters and suggested next resource. Progress uses the existing validated local workspace and backup format. Archived resources retain saved status; public counts reflect current admin content. No additional student data is transmitted.

## V18 technical books
Git, DSA, machine learning and SQL books upgraded with 16 additional worked lessons and four navigable indexes. Original 64 pages preserved. The active catalogue stays at 97 items; replacement aliases migrate bookmarks and learning progress. Other nine main books remain unchanged.
