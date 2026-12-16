import json,subprocess,sys,time
from playwright.sync_api import sync_playwright,expect
server=subprocess.Popen([sys.executable,"-m","http.server","8766","--bind","127.0.0.1"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
time.sleep(1)
try:
    with sync_playwright() as p:
        browser=p.chromium.launch()
        page=browser.new_page()
        errors=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.on("dialog",lambda d:d.accept())
        config={"version":1,"notice":"","disabled":[],"resources":[],"prompts":[],"practice":[]}
        def api(route):
            if route.request.method=="POST":
                data=route.request.post_data_json
                assert data["sha"]=="test-sha"
                config.update(data["content"])
                route.fulfill(json={"username":"ashishsingh256259","sha":"new-sha","content":config,"commit":"abcdef1234"})
            else: route.fulfill(json={"username":"ashishsingh256259","sha":"test-sha","content":config})
        page.route("**/api/admin-content",lambda r:r.fulfill(status=401,json={"error":"Sign in with GitHub"}))
        page.goto("http://127.0.0.1:8766/admin.html")
        expect(page.locator("#login")).to_be_visible()
        expect(page.locator("#dashboard")).to_be_hidden()
        expect(page.locator("#adminId")).to_be_visible()
        expect(page.locator("#adminPassword")).to_be_visible()
        page.unroute("**/api/admin-content")
        page.route("**/api/admin-content",api)
        page.route("**/api/admin-auth",lambda r:r.fulfill(json={"signedOut":True,"username":"QA-owner"}))
        page.locator("#adminId").fill("QA-owner")
        page.locator("#adminPassword").fill("test-only-password")
        page.locator("#signIn").click()
        expect(page.locator("#dashboard")).to_be_visible()
        expect(page.locator("#resCount")).to_have_text("97")
        page.locator("#notice").fill("QA announcement")
        page.locator("#modules input").nth(5).uncheck()
        page.locator('[data-tab="resources"]').click()
        page.locator("#resourceList button").first.click()
        page.locator("#rhidden").check()
        page.locator("#resourceForm button[type=submit]").click()
        expect(page.locator("#resCount")).to_have_text("96")
        page.locator('[data-tab="prompts"]').click()
        page.locator("#ptitle").fill("QA prompt title")
        page.locator("#promptForm button[type=submit]").click()
        page.locator('[data-tab="practice"]').click()
        page.locator("#qtitle").fill("QA practice title")
        page.locator("#questionForm button[type=submit]").click()
        page.locator("#newQuestion").click()
        page.locator("#qgroup").fill("QA new set")
        page.locator("#qtitle").fill("New QA exercise")
        page.locator("#qquestion").fill("What is 2 + 2?")
        page.locator("#qsteps").fill("Add the numbers")
        page.locator("#qanswer").fill("4")
        page.locator("#questionForm button[type=submit]").click()
        expect(page.locator("#practiceCount")).to_have_text("128")
        page.locator("#questionArchive").click()
        expect(page.locator("#practiceCount")).to_have_text("127")
        page.locator("#questionArchive").click()
        expect(page.locator("#practiceCount")).to_have_text("128")
        page.locator('[data-tab="prompts"]').click()
        page.locator("#newPrompt").click()
        page.locator("#pgroup").fill("QA new category")
        page.locator("#ptitle").fill("New QA prompt")
        page.locator("#ptext").fill("Explain an example.")
        page.locator("#promptForm button[type=submit]").click()
        expect(page.locator("#promptCount")).to_have_text("61")
        page.locator("#promptArchive").click()
        expect(page.locator("#promptCount")).to_have_text("60")
        page.locator("#promptArchive").click()
        expect(page.locator("#promptCount")).to_have_text("61")
        page.locator('[data-tab="account"]').click()
        expect(page.locator("#usernameForm")).to_be_visible()
        expect(page.locator("#passwordForm")).to_be_visible()
        page.locator("#review").click()
        expect(page.locator("#reviewText")).to_contain_text("New QA exercise")
        page.locator("#closeReview").click()
        page.locator("#publish").click()
        expect(page.locator("#status")).to_contain_text("Published successfully")
        assert config["notice"]=="QA announcement"
        assert config["disabled"]==["practice"]
        assert config["resources"][0]["adminHidden"] is True
        assert config["prompts"][0]["title"]=="QA prompt title"
        assert config["practice"][0]["title"]=="QA practice title"
        assert page.evaluate("localStorage.length===0 && sessionStorage.length===0")
        page.locator("#logout").click()
        expect(page.locator("#login")).to_be_visible()
        public=browser.new_page()
        public.on("pageerror",lambda e:errors.append(str(e)))
        public.route("**/api/public-content",lambda r:r.fulfill(content_type="application/javascript",body="globalThis.studentPublishedContent = "+json.dumps(config)+";"))
        public.goto("http://127.0.0.1:8766/")
        expect(public.locator("#siteNotice")).to_have_text("QA announcement")
        assert public.evaluate("publicResourceCount()")==96
        assert public.evaluate("detailedPrompts[0].title")=="QA prompt title"
        assert public.evaluate("practiceQuestions[0].title")=="QA practice title"
        assert public.evaluate("practiceQuestions.length")==128
        assert public.evaluate("detailedPrompts.length")==61
        public.goto("http://127.0.0.1:8766/#resources/practice")
        expect(public.locator("#home")).to_be_visible()
        assert not errors,errors
        print("PASS mocked admin UI and public content integration",flush=True)
        browser.close()
finally: server.terminate()
