"""Optional headless smoke test. Requires a running SYNTHETIC picker; never enables flicker.
Install playwright separately. Uses a fresh temporary browser profile, no personal browser data.
"""
import argparse,json
from pathlib import Path
from playwright.sync_api import sync_playwright
p=argparse.ArgumentParser();p.add_argument('--chrome',default='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome');p.add_argument('--url',default='http://127.0.0.1:8765');p.add_argument('--output',default='results/ssvep-ui');a=p.parse_args();out=Path(a.output);out.mkdir(parents=True,exist_ok=True)
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=a.chrome,headless=True,args=['--disable-background-timer-throttling']);page=browser.new_page(viewport={'width':1400,'height':1100},device_scale_factor=1)
 errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto(a.url);page.get_by_text('SYNTHETIC · no human EEG',exact=True).wait_for();page.wait_for_timeout(2500)
 assert not page.locator('#ack').is_checked();assert page.locator('.intent').count()==8
 page.locator('#quality').click();page.locator('.electrode').first.wait_for(timeout=5000);assert page.locator('.electrode').count()==2
 page.screenshot(path=str(out/'picker.png'),full_page=True)
 page.locator('#calibrate').click();page.wait_for_timeout(200);assert 'Read the warning' in page.locator('#status').inner_text();assert not page.locator('#ack').is_checked()
 page.wait_for_timeout(2500);page.locator('#start').click();page.wait_for_timeout(500);page.get_by_role('button',name='Plan the next steps.').click();
 try:page.locator('#confirm[open]').wait_for(timeout=15000)
 except Exception:
  print('UI status:',page.locator('#status').inner_text());print('Display:',page.locator('#timing').inner_text());page.screenshot(path=str(out/'failure.png'),full_page=True);raise
 assert not page.locator('#ack').is_checked();page.screenshot(path=str(out/'confirmation.png'),full_page=True);page.locator('#confirmYes').click();page.wait_for_timeout(300)
 result=json.loads(page.locator('#output').inner_text());assert result['synthetic'] and result['abstained'] and result['intent_id'] is None and not result['automatic_execution_allowed']
 response=page.request.post(a.url+'/start',data={},headers={'Origin':a.url});assert response.status==403
 page.locator('#start').click();page.wait_for_timeout(300);page.keyboard.press('Escape');page.wait_for_timeout(200);assert 'Resting' in page.locator('#status').inner_text()
 assert not errors,errors
 (out/'verification.json').write_text(json.dumps({'synthetic_only':True,'flicker_enabled':False,'checks':['static initial screen','eight controls','quality rows','warning gate','injected synthetic target','dwell then separate confirmation','synthetic output abstains','CSRF rejection','Escape stops'],'browser_errors':errors},indent=2))
 browser.close();print('Static synthetic UI smoke test passed.')
