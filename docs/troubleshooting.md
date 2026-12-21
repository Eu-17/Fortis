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
When I added an empty file named like a model, the 10 failed checks passed. This shows that the cause was a missing model file. The last screenshot shows this.

**Evidence:**

[Install log from 19 December](evidence/01-install-log-19-dec.txt) (the failures are at the end)

![The error: no model is loaded](evidence/01_no_model.png)

![Result: 10 failed, 229 passed](evidence/02_no_model.png)

![All tests pass with an empty model file](evidence/01_fake_model.png)

**Proper fix:** to do

## 2. Fortis shows a startup error
**Date:** 19 December 2026

**What I saw:**
I ran the setup again after downloading the model and all 239 checks passed. When Fortis tried to start, a window came up with this title: Fortis Server Failed to Start, which contained the message: Health check failed after retries.

**Why it happened:**

**How I got past it:**

**How I proved the cause:**

**Evidence:**

![Fortis startup error](evidence/02-startup-error.png)

**Proper fix:** to do