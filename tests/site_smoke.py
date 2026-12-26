"""Optional UI smoke test. Install Playwright and its Chromium first."""
import argparse
import json
import os
from pathlib import Path
import sys
from urllib.parse import urlparse

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
SITE = (ROOT/"docs/index.html").as_uri()
sys.path.insert(0,str(ROOT/"skills/mathforge/scripts"))
import atg


def expect(value, note):
    if not value:
        raise AssertionError(note)


def run(pw, url, executable):
    opts = {"executable_path":executable} if executable else {}
    browser = pw.chromium.launch(headless=True, **opts)
    page = browser.new_page(viewport={"width":1320,"height":940},locale="en-US")
    page.set_default_timeout(6000)
    failures = []
    page.on("pageerror",lambda error: failures.append(str(error)))
    page.on("response",lambda res: failures.append(str(res.status)+" "+res.url) if res.status>=400 else None)
    # Test what the app would copy without touching the system clipboard.
    page.add_init_script("""Object.defineProperty(navigator,"clipboard",{value:{
      writeText: async text => { window.copied=text; }
    }});""")
    page.goto(url)
    page.wait_for_selector(".profiles")
    def click(sel):
        page.locator(sel).click()

    def copied(sel):
        page.evaluate("window.copied=null")
        click(sel)
        page.wait_for_function("window.copied!==null")
        return page.evaluate("window.copied")

    def replay():
        if not page.locator("#replay").is_visible():
            click("#export")
        data = json.loads(copied("[data-copy=json]"))
        cmd = copied("[data-copy=cmd]")
        expect(json.loads(cmd.split("'")[1])==data,"JSON differs from copied CLI")
        return atg.ACTIONS[cmd.split()[-1]](**data)

    expect(replay()["sum_min"]=="1/3","initial obstruction")
    click("#why")
    expect(page.locator(".allcuts .good").count()==7,"all separate cuts")
    click("[data-step='1']")
    expect(page.locator("[data-cut='1']").get_attribute("aria-pressed")=="true","cut stepper")
    click("[data-swap]")
    expect(not replay()["excluded_by_joint_bound"],"different order")
    page.locator("#p-r").press("End")
    expect(page.locator(".verdict").inner_text().startswith("Single cut"),"single cut priority")
    page.locator("#p-e").press("End")
    expect(not replay()["individually_failed"],"high error condition")
    expect("95%" in copied("#forAI"),"AI prompt must follow input")
    share = copied("#share")
    if urlparse(url).scheme=="file":
        share = url + "?" + urlparse(share).query
    page.goto(share)
    page.wait_for_selector(".profiles")
    expect(page.locator("#p-r").input_value()=="16","share r")
    expect("BADC" in page.locator("[data-swap]").inner_text(),"share order")
    click("#resetLab")
    expect(replay()["sum_min"]=="1/3","reset")
    click("[data-lab=geometry]")
    expect(replay()["price_bits"]=="24","triangle price")
    page.locator(".plane").scroll_into_view_if_needed()
    point = page.locator("[data-point=D]").bounding_box()
    box = page.locator(".plane").bounding_box()
    x, y = point["x"]+point["width"]/2, point["y"]+point["height"]/2
    page.mouse.move(x,y)
    page.mouse.down()
    page.mouse.move(x+box["height"]*8*48/408,y,steps=10)
    page.mouse.up()
    expect("11, 3" in page.locator("#coords").inner_text(),"pointer drag")
    click("[data-dy='1']")
    expect("11, 4" in page.locator("#coords").inner_text(),"move controls")
    click("[data-shape]")
    expect(replay()["width"]=="12","collinear points")
    click("[data-lab=rank]")
    expect(replay()["rank_at_least"]==54,"grid default")
    click("[data-value='1']")
    expect(replay()["optimum_one_cut"]==64,"integral case")
    click("#language")
    expect("误差" in page.locator("#title").inner_text(),"Chinese title")
    expect("小" in copied("#forAI"),"Chinese prompt")
    click("#language")
    expect("skills add Smart-turtle/MathForge-ATG" in copied("#copyInstall"),"install")
    for viewport in (320,375,393,685,768,820,1024,1440):
        page.set_viewport_size({"width":viewport,"height":850})
        for lang in ("en","zh"):
            for name in ("cuts","geometry","rank"):
                click("[data-lab="+name+"]")
                expect(page.evaluate("document.documentElement.scrollWidth<=innerWidth"),(viewport,lang,name))
            click("#language")
    # UI grading and bilingual state persistence, using the public key as a fixture.
    answers = [json.loads(l) for l in (ROOT/"benchmark/answers.jsonl").read_text(encoding="utf8").splitlines()]
    expect("symmetric" in copied("#prompt"),"question-only prompt")
    for i,row in enumerate(answers):
        page.select_option("#jump",str(i))
        click("[data-answer="+row["answer"]+"]")
        expect(page.locator(".reason.yes").is_visible(),row["id"])
    expect("24 correct" in page.locator("#score").inner_text(),"full fixture score")
    click("#language")
    expect("答对 24" in page.locator("#score").inner_text(),"bilingual answers")
    page.once("dialog",lambda dialog:dialog.accept())
    click("#restart")
    click("[data-answer=A]")
    expect(page.locator(".reason.no").is_visible(),"incorrect answer path")
    click("#next")
    click("#prev")
    expect(page.locator(".reason.no").is_visible(),"preserve attempts")
    page.evaluate("() => {navigator.clipboard.writeText=async()=>{throw Error('denied')}}")
    click("#prompt")
    expect(page.locator("dialog textarea").is_visible(),"copy fallback")
    expect("实对称" in page.locator("dialog textarea").input_value(),"manual copy content")
    expect(not failures,failures)
    browser.close()
    print("All three labs, copied prompts, problem grading, links and 48 viewport/language/lab combinations OK.")


if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url",default=SITE)
    parser.add_argument("--chromium",default=os.environ.get("CHROMIUM"))
    options=parser.parse_args()
    with sync_playwright() as playwright:
        run(playwright,options.url,options.chromium)
