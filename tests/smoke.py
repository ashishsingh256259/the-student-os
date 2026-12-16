import json, os, subprocess, sys, tempfile, time
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

server = subprocess.Popen([sys.executable, "-m", "http.server", "8765", "--bind", "127.0.0.1"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
base = "http://127.0.0.1:8765/"
time.sleep(1)
try:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        ctx = browser.new_context(viewport={"width": 1280, "height": 900}, accept_downloads=True, permissions=["clipboard-read","clipboard-write"])
        page = ctx.new_page()
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("dialog", lambda d: d.accept())
        page.goto(base)
        def route(path, view):
            page.goto(base + "#" + path)
            expect(page.locator("#" + view)).to_be_visible()
        def fill(id, value): page.locator("#"+id).fill(value)
        def click(id): page.locator("#"+id).click()
        def has(id, value): expect(page.locator("#"+id)).to_contain_text(value)
        def state(): return page.evaluate("JSON.parse(localStorage.getItem('student-os-web-v1') || '{}')")
        expect(page.locator("#homeCards .goal-card")).to_have_count(6)
        fill("homeSearch","CGPA")
        expect(page.locator("#homeCards .goal-card")).to_have_count(1)
        fill("homeSearch","")
        click("showAllTools")
        expect(page.locator("#homeCards .goal-card")).to_have_count(12)
        print("PASS dashboard and search", flush=True)
        route("tools/attendance","tools")
        for a,h,t,out in [("42","60","75","12 classes"),("45","60","75","miss: 0"),("42","60","100","Cannot reach 100%"),("61","60","75","Enter valid")]:
            fill("attended",a); fill("held",h); fill("target",t); click("attendanceBtn"); has("attendanceOut",out)
        route("tools/cgpa","tools")
        g=page.locator("#gradeRows input");g.nth(0).fill("8");g.nth(1).fill("3");g.nth(2).fill("10");g.nth(3).fill("1");click("gradeCalc");has("gradeOut","8.50")
        g.nth(1).fill("0");click("gradeCalc");has("gradeOut","Enter valid")
        page.get_by_role("button",name="Remove course",exact=True).first.click();click("gradeCalc");has("gradeOut","10.00")
        click("gradeReset");expect(page.locator("#gradeRows .grade-row")).to_have_count(2)
        route("tools/focus","tools")
        page.locator('[data-min="5"]').click();has("timer","05:00");click("timerStart");page.wait_for_timeout(1200);expect(page.locator("#timer")).not_to_have_text("05:00");click("timerStart");has("timerStatus","Paused");click("timerReset");has("timer","05:00")
        print("PASS attendance, CGPA and focus timer", flush=True)
        route("tools/semester","tools")
        fill("subName","Data Structures");fill("subAtt","42");fill("subTotal","60");fill("subTarget","75");click("subSubmit");has("subjectList","Attend 12")
        page.locator("#subjectList").get_by_role("button",name="+ Attended",exact=True).click();has("subjectList","43 / 61")
        fill("semTaskTitle","Revision");fill("semTaskDue","2027-01-15");click("semTaskSubmit");has("semesterTaskList","Revision")
        page.locator("#semesterTaskList").get_by_role("button",name="Mark done").click();page.locator("#semFilter").select_option("done");has("semesterTaskList","Completed")
        route("tools/planner","tools");fill("week-Mon","Revise arrays")
        page.reload();expect(page.locator("#week-Mon")).to_have_value("Revise arrays")
        assert state()["semester"]["subjects"][0]["att"] == 43
        assert state()["semester"]["tasks"][0]["done"] is True
        print("PASS semester, tasks, weekly planner and reload", flush=True)
        route("career/roadmap","career")
        page.locator("#tasks input").first.check();has("taskProgress","1/30")
        route("build/projects","build");page.locator("#projects").get_by_role("button",name="Choose project").first.click()
        fill("proofLink","https://example.com/demo");fill("proofNotes","Implemented and tested a sample project");click("saveProof")
        click("useProof");expect(page.locator("#apply")).to_be_visible();expect(page.locator("#rprojects")).to_have_value(__import__("re").compile("Implemented"))
        fill("rname","Test Student");fill("reducation","B.Tech");fill("rskills","Python, Git");fill("rcontact","test@example.com");has("resumeName","Test Student");has("resumeCompletion","5/5")
        with page.expect_download() as d: click("resumeDownload")
        assert "resume.txt" in d.value.suggested_filename
        route("apply/tracker","apply");fill("company","Example Corp");fill("job","Intern");fill("appDate","2027-01-15");page.locator("#appForm button[type=submit],#appForm button:not([type])").first.click()
        has("appRows","Example Corp");page.locator("#appRows select").first.select_option("Interview");assert state()["apps"][0]["status"]=="Interview"
        with page.expect_download() as d: click("csv")
        assert d.value.suggested_filename.endswith(".csv")
        route("apply/matcher","apply");fill("jd","Python, SQL, Git");fill("mySkills","Python, Git");click("matchBtn");has("matchOut","2/3")
        route("apply/interview","apply");click("mockNext");question=page.locator("#mockQuestion").inner_text();fill("mockAnswer","My answer to the second question");page.reload();expect(page.locator("#mockQuestion")).to_have_text(question);expect(page.locator("#mockAnswer")).to_have_value("My answer to the second question");click("mockReveal");click("mockGood");has("mockProgress","1 understood")
        print("PASS career roadmap, project, resume, tracker, matching and mock interview", flush=True)
        route("resources/library","resources");assert page.evaluate("learningItems.length")==97
        route("resources/06","resources");has("topicStudyHeader","Git");expect(page.locator(".topic-step")).to_have_count(4)
        page.locator("#libraryQuickFilters button[data-kind=Revision]").click();expect(page.locator("#resourcesGrid .library-card")).to_have_count(1)
        page.locator("#resourcesGrid .library-card button").first.click();assert len(state()["saved"])==1
        route("resources/saved","resources");expect(page.locator("#resourcesGrid .library-card")).to_have_count(1);click("resetResources");expect(page.locator("#libraryIntro")).to_be_visible()
        route("resources/practice","resources");has("practiceTotal","127")
        page.locator("#practiceCard").get_by_role("button",name="Reveal worked solution").click();page.locator("#practiceCard").get_by_role("button",name="Understood",exact=True).click();has("practiceDone","1")
        route("resources/shelf","resources");fill("personalTitle","Test link");fill("personalURL","https://example.com");page.locator("#personalForm button[type=submit],#personalForm button:not([type])").first.click();has("personalList","Test link")
        route("tools/prompts","tools");has("promptCount","60");fill("promptSearch","coding");assert page.locator("#prompts .prompt-card").count()>0;page.locator("#prompts .prompt-card button").first.click();expect(page.locator("#toast")).to_contain_text("Copied")
        print("PASS resource filters, bookmarks, practice, shelf and prompt copy", flush=True)
        route("data","data")
        with page.expect_download() as d: click("export")
        backup=Path(d.value.path()).read_bytes();assert json.loads(backup)["resume"]["rname"]=="Test Student"
        page.locator("#importFile").set_input_files({"name":"backup.json","mimeType":"application/json","buffer":backup})
        expect(page.locator("#toast")).to_contain_text("restored",ignore_case=True)
        route("apply/resume","apply");expect(page.locator("#rname")).to_have_value("Test Student")
        route("data","data");fill("backupPassword","test-password-123");fill("backupConfirm","test-password-123")
        with page.expect_download(timeout=30000) as d: click("encryptBackup")
        encrypted=Path(d.value.path()).read_bytes();assert b"Test Student" not in encrypted
        fill("backupPassword","test-password-123")
        page.locator("#encryptedFile").set_input_files({"name":"encrypted.json","mimeType":"application/json","buffer":encrypted})
        expect(page.locator("#toast")).to_contain_text("Encrypted backup restored",timeout=15000)
        assert state()["resume"]["rname"]=="Test Student"
        print("PASS plain and encrypted backup export/import", flush=True)
        mobile=browser.new_context(viewport={"width":360,"height":800},is_mobile=True,has_touch=True)
        m=mobile.new_page();m.on("pageerror",lambda e:errors.append(str(e)))
        for path in ["home","tools/semester","tools/cgpa","apply/resume","career/setup","resources/library","resources/06","resources/practice","data"]:
            m.goto(base+"#"+path);m.wait_for_timeout(150)
            assert m.evaluate("document.documentElement.scrollWidth <= innerWidth + 2"), "Horizontal overflow: "+path
        assert not errors, errors
        print("PASS mobile viewport navigation, no JavaScript page errors",flush=True)
        browser.close()
finally:
    server.terminate()
