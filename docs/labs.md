# Lab results

## Lab 1: First chat

**Date:** 1 January 2027

**Question:** What are the OWASP Top 10 risks I should check first in a new web application?

**Expected result (from the lab sheet):**
According to the lab sheet, Fortis should respond like a security consultant. It should provide clear and specific advice based on recognised frameworks such as the OWASP Top 10, NIST CSF and CIS Controls, while avoiding generic chatbot responses.

**What Fortis got right:**
Fortis listed the first five risks in the same order as the OWASP Top 10 for 2021. It put Broken Access Control first and explained why it matters. For example, a user could see another person's private data if the application does not check who owns it.

Under A03 (Injection), Fortis correctly matched SQL injection to CWE-89 and command injection to CWE-77. It also identified cross-site scripting (XSS) as CWE-79 and recognised that CWE-200 can apply when sensitive information is exposed to someone without permission.

**What Fortis got wrong or missed:** 
Fortis called the 2021 list current, although OWASP had already released the 2025 edition. Even against the 2021 list it chose, Fortis got the headings for A06 to A09 wrong. The answer also stopped at the start of A10 without explaining server-side request forgery (SSRF).

Across the five screenshots, Fortis used 14 different Common Weakness Enumeration (CWE) codes in 16 examples. Only two examples matched both the weakness and its OWASP 2021 category in MITRE's list. These were SQL injection and command injection.

**How I checked:**
I used Qwen 3.5 9B to list the IDs. I checked all 14 CWE codes on https://cwe.mitre.org/index.html, and the OWASP headings on https://owasp.org/Top10/2021/ and comapred it to Fortis output. I did not check the CIS or NIST IDs.

**Screenshots:** `evidence/lab1-1.png` to `evidence/lab1-5.png`
