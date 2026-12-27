# Troubleshooting log

## 1. Setup stops with 10 failed tests
**Date:** 19 December 2026

**What I saw:**
When I ran bash setup.sh, it ended with 10 failed checks and 229 passed, and Fortis did not open. This is in the install log. The first two screenshots show the same failure when I repeated only the tests on 21 December.

**Why it happened:**
The 10 failed checks all involve making reports and Fortis refuses to make reports without an AI model. At that time, I had not downloaded a model yet, so those checks failed. I could not download one either on Fortis because the setup stops when a check fails so the app never opens.

**How I got past it:**
After I downloaded the Qwen3.5-4B model and ran the setup again in the VS Code terminal, all 239 checks passed. But when Fortis tried to start, it showed an error: "Fortis Server Failed to Start". I cover this in entry 2.

**How I proved the cause:**
When I added an empty file named like a model, the 10 failed checks passed. This shows that the cause was a missing model file. The third screenshot shows this.

**Evidence:**

[Install log from 19 December](evidence/01-install-log-19-dec.txt) (the failures are at the end)

[Second setup log, 19 December](evidence/02-second-setup-log-19-dec.txt) (all 239 checks pass on line 42)

![The error: no model is loaded](evidence/01_no_model.png)

![Result: 10 failed, 229 passed](evidence/02_no_model.png)

![All tests pass with an empty model file](evidence/01_fake_model.png)

![Same command before and after the fix](evidence/01-fix-before-after.png)

**Proper fix:**
On 25th December, I changed the conftest.py file to make a temporary Fortis folder just for the tests and put an empty model file in it. I ran the same command before and after the change, and it went from 10 failed and 229 passed to all 239 passed. It also stops the tests from overwriting my saved model choice.
I could have skipped the 10 tests when there's no model, but real report bugs would go unnoticed on every new computer. Fortis would still open but the reports could be broken and no one would know.

## 2. Fortis shows a startup error
**Date:** 19 December 2026

**What I saw:**
I ran the setup again after downloading the model and all 239 checks passed. When Fortis tried to start, a window came up with this title: Fortis Server Failed to Start, which contained the message: Health check failed after retries.

**Why it happened:**
The first time Fortis started, it was downloading a search model which was 133 MB. It could not respond until the download was done. But Fortis only waits for about 10 seconds, hence the error.

**How I got past it:**
I copied the URL from the terminal and pasted it in my browser (Safari) directly. This worked because Fortis was running behind the error window.

**How I proved the cause:**
On 23 December, I started Fortis twice, each time with an empty data folder. The first time, I made it download the model again and there was an error in starting Fortis. The second time, the model was already saved and there was a URL to open Fortis. The only difference was the search model, so the download is what caused the error.

**Evidence:**

![Fortis startup error](evidence/02-startup-error.png)

![Fails while downloading the model, runs once it is saved](evidence/02-download-test.png)

[Second setup log, 19 December](evidence/02-second-setup-log-19-dec.txt) (the error is on line 76, while the download is at 0%; colour codes and repeated progress lines removed)

![A first start works, a real failure still shows an error, and all 239 tests pass](evidence/02-fix-after.png)

**Proper fix:**
On  26th December, I changed desktop/app.py so that Fortis keeps waiting and prints the message "starting Fortis. The first start can take a few minutes, because it downloads a search model.", while the server comes up. It stops waiting if the server crashes or 10 minutes pass. 

I checked it three ways. A first start with the download worked, using the same command that failed on 23 December, 2026. With the download blocked, it still showed the error. All 239 tests passed. 

I could have raised the limit, for example from 10 seconds to 60 seconds, but a slow download could take longer than that. If Fortis really couldn't start, you'd also wait the full 60 seconds to find out.

One limitation is that the Fortis window only opens when everything is ready. Until then the message is only in the terminal.

## 3. The error window hides the reason
**Date:** 19 December 2026

**What I saw:**
On 19th December, 2026 Fortis start-up error window showed nothing at all after  "..last error".

**Why it happened:**
The window treated the reason as a code because it is built like a webpage. Web pages use "<>" to mark code so the error window treated the reason as code and therefore did not show it. This is the same type of mistake that causes cross-site scripting (XSS). Since the message comes from Fortis and not the user, the risk here is low.

**Proper fix:**
On 27 December, 2026, I used html.escape in desktop/app.py to display < and > as plain text. This made the reason visible, but the end of the text was cut off. I then enabled text wrapping so that longer reasons would appear in full on multiple lines. 
I then tried to launch Fortis with the download blocked. The application failed to start and the window displayed the full error message, ending with "connection refused". I also ran the test again and all 239 passed. 

**Evidence:**

![Before: no reason after "Last error:"](evidence/02-startup-error.png)

![After: the reason shows in full](evidence/03-error-window-after.png)