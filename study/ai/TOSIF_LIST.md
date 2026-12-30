# Tosif ki list — jab samay ho, yahin se (Claude update karta rehta hai)
Updated: 2026-12-09 23:59 Kuwait. Tosif poochhein "kya pending hai" -> ye list (chhoti karke) batao.

## A. Tosif se chahiye (aasaan se mushkil)
| # | Kaam | Kyun | Kitna time | Status |
|---|---|---|---|---|
| A1 | Office PC par YouTube robot: Python install + office_pc_robot.zip (tools/laptop/) -> OFFICE_PC_24_GHANTE.bat (token ek baar paste; Startup mein khud judta) | 24 ghante 1 video/min; pending 64 + nayi | 10-15 min | DONE 29 Nov (chal raha) |
| A2 | Laptop robot: naya yt_robot.py (SSL fix) se 23 scripts ka backup upload | — (scripts browser se already upload ho gayi) | 2 min | optional |
| A3 | Dost ke Claude: video packet ab ROBOT khud banata hai (29 Nov) — study/experts/friend_claude/auto/LATEST.md me download links; 7 packet (139 video) taiyaar. Purane 9 haath-wale batch bhi baaki | Claude usage bachat: robot saaf/chhota karta hai (raw ka ~25%) | har packet 1 chat | jab maangein tab link dena |
| A4 | Kaggle free account + API token -> GitHub secret KAGGLE_KEY | Nifty 1-min 2015-24 (intraday niyam ka lamba test) | 10 min | DONE 3 Dec: data/intraday_long (Nifty/BankNifty/FinNifty/VIX 1-min 2015-May 2026) |
| A5 | Angel One SmartAPI | India account, Tosif Kuwait -> nahi chal raha. Hal data_hunter (G8) dhoondh raha | — | PENDING (delete nahi) |
| A6 | Options ki 2-3 kitaabein (Natenberg, Sinclair 'Positional Option Trading', Connors) — sirf agar khareedna ho | asli option knowledge | — | Tosif ka faisla |
| A7 | SEBI F&O P&L reports 2023/2024 + intraday 2024 PDF (laptop/office se download -> books/) | robot cloud se nahi le pa raha | 5 min | DONE 5 Dec: 5 PDF books/SEBI_* (2026 wali 2 nayi studies bhi) |
| A10 | Fyers khata + API app (muft; NRI ko API milta hai — dost-Claude P24 CONFIRMED). Angel SmartAPI ki jagah sabse aasaan raasta | NSE scraping band karke kanooni data | 15-20 min | Tosif ka faisla |
| A9 | Muft backup AI key | — | — | CHHODA 3 Dec: Cerebras card maangta, Mistral API 402 (paid). Gemini+Groq kaafi |
| A11 | **Paper badlaav ki haan/na (9 Dec raat study, r196-r209)**: (1) GAPFADE stop = entry+2% (5m-high+0.5% ki jagah), target nahi — jeet 42%, avg jeet/haar 1.77->2.06, 3 saal 13/13 timahi +; (2) Nifty USFADE line band (11 saal ~0), BankNifty line rakho; (3) ORB band/control (11 saal edge ~0); (4) FUT_EXP sirf monthly expiry par (weekly ke agle din kuch nahi); (5) naya paper 'ZONE_BO' (R1+PDH/S1+PDL breakout, 15:15 exit, t3.1, 3 index par +); (6) monthly expiry par 15:00 se pehle naked option short band; (7) intra paper GAPBOUNCE band (r210: 3 saal −0.49%/sauda); (8) TRENDDAY + USNIGHT band (r211 −0.17%, r212 theta se kam); (9) EQ_DIP band (r213 har daur bazaar se peeche) | Tosif: "1.6 wala follow karo ya usse best" — yeh best mile | 1 jawab | 28 Dec Tosif HAA: sirf (1) GAPFADE stop entry+2% lagaya (paper/engine.py). 29 Dec Tosif: study/paper ke liye poori permission -> faisla live nateeje se: (8) USNIGHT BAND (live 11 saude ghaata); (4) FUT_EXP mahina-only + OPT_BUY_EXP band pehle hi 23 Dec (r383); (2) USFADE, (3) ORB, (7) GAPBOUNCE, (8) TRENDDAY chalu rakhe (live me kama rahe, backtest se ulta -> 20+ live saude par dobara); (9) EQ_DIP chalu (live 7 saude +), (5) ZONE_BO, (6) baaki — Claude agli study me |
| A12 | **Naya paper idea PREEX (10 Dec, r248)**: dividend ex-date se 7 din pehle kharido, ex se ek din pehle becho (dividend nahi lena) — 23 saal me 6 din me +0.65% bazaar se upar (cost baad +0.40), yield ≥3% wale +2% (65% jeet). Record-date calendar robot (G-RECORDDATE) bane to paper line shuru karein? | Claude: analysis, forward check baaki | 1 haan/na | DONE 10 Dec: Tosif 'kardo' -> DIV_RUNUP paper (5 Nov se chal raha) me r248 ke hisaab se window ex 2-7 din, yield >=1.5% |
| A13 | **Muft AI aur badhao (10 Dec)**: GitHub Models DONE (robot token); NVIDIA_KEY Tosif ne 10 Dec daal di (Groq ke baad backup). Cerebras = card maangta (3 Dec aur 10 Dec dono baar) -> CHHODA; Mistral = 403/402 -> BAND. Dono dobara kabhi suggest nahi. | Claude | - | DONE |
| A8 | Bahut zaroori video jo robot na le paaye -> Tosif manually transcript/notes | kaam na ruke | — | jab Claude bataye |

## B. YouTube
- Pending: study/experts/laptop_links_pending.txt (91, hotspot block). Office PC robot sabse pehle ye.
- Naye channels/videos: robot queue (study/experts/queue.csv) + Gemini reader khud. Tosif ke link -> study/experts/user_links.txt.

## C. Kitaabein / reports
- Padhi: Motilal WCS 12-30 + 5 papers. Wishlist: study/experts/books/wishlist.csv. Option books upar A6.

## D. Naye websites / data sources (Claude + data_hunter)
- study/ai/data_gaps.csv (G1-G8) + study/ai/data_hunt.md (Gemini/Groq ke jawab)
- Mile (27 Nov): Kaggle Nifty/BankNifty minute data, Zenodo Nifty options 1-min 2017-20, GitHub NSE minute data repos

## E. Aur AI helpers (Tosif: muft ya bahut sasta, achhi quality, kam limit wale bekaar)
- Abhi: Gemini (free key), Groq (free key), dost ka Claude.
- Jaanch (27 Nov raat, web): robot ke liye top 3 (sab OpenAI-jaisa API, bina card):
  1. Cerebras — ~1M tokens/din muft, bahut tez -> Gemini quota khatam (aaj 429) hone par backup. Account + key = 5 min.
  2. Mistral La Plateforme — sabse bada muft token hissa, achhi quality -> transcripts/notes padhna.
  3. OpenRouter :free — ek key se 25+ models; 50 req/din muft, EK BAAR $10 dalne par 1000/din (sabse sasta upgrade).
  Bonus: GitHub Models — aapke GitHub se hi (nayi account nahi), par limits tight. Groq pehle se hai.
  Tosif ke liye: Cerebras + Mistral ki muft key banana (har ek 5 min) -> robot ka 'free AI chain' (ek ruke to agla). Paisa: abhi nahi; OpenRouter $10 tabhi jab muft kam pade.

## F. Ho gaya (yaad ke liye)
- 27 Nov: laptop YouTube robot bana, 23 scripts GitHub par; Gemini ab transcripts padhta hai; data_hunter robot; US-fade + jackpot walk-forward.

## 9 Dec 2026 — transcripts zyada padhne ke liye (Tosif se chahiye, sab muft)
- (Mistral/Cerebras: 3 Dec ko already koshish ho chuki — A9 CHHODA: Cerebras card maangta, Mistral 402. Dobara Tosif se nahi maangna. 9 Dec ko Claude ne galti se phir suggest kiya tha.)
- [ ] (optional) OpenRouter free key -> Secret OPENROUTER_API_KEY (":free" models, 50/din) — abhi tak try nahi hua.
- [ ] (optional) Laptop/office PC robot par Ollama + chhota model (qwen/llama 7-8B): raat bhar transcripts padhe, koi quota nahi. Claude script likh dega.
- Claude ne khud kiya (9 Dec): reader me model rotation (Gemini lite/gemma + Groq 5 models, quota per-model), Groq ko transcript ka "ghana" hissa, Groq cap 15->40/run, priority order.
- [ ] (9 Dec) PC par AI padhne wala robot: Ollama install + ai_reader_robot.zip (YouTube robot wale folder me) + AI_PADHNE_WALA.bat. WiFi par (2-5 GB model download). Office PC behtar.

## 21 Dec 2026 — data ke liye Tosif ke steps (pending tak yahin rahega)
1. Network access me jodo (jahan huggingface.co joda tha): dbie.rbi.org.in, mausam.imd.gov.in, fpi.nsdl.co.in, portwatch.imf.org, en.wikipedia.org
2. (Ichha ho to) Nifty PE/PB/Div-yield CSV khud download: https://www.niftyindices.com/reports/historical-data
3. Fundamentals: kuch nahi karna — Bigdata.com se candidate shares ki 5-saal jaanch Claude karega.
4. Angel API (G8): pehle jaisa pending.

- 21 Dec shaam: 5 site judi. Wikipedia chala (r361). Baaki ke liye aur domain: imdpune.gov.in (monsoon lambi series), hub.arcgis.com + services9.arcgis.com (Hormuz). RBI DBIE: site ka certificate mel nahi khata -> abhi nahi chalega (Tosif kuch nahi kar sakte).

- (23 Dec raat, r392) Sawal: PLAYBOOK ke saath ek 'M52 shadow' paper line (sirf momentum + 52-hafte-high, 15+15 share) chalayein? Purane data me kamai zyada (+6-8%/saal) par girawat gehri aur sabut pakka nahi (t<2). Sirf paper.

- (24 Dec, source run) Office-PC local AI (qwen2.5:7b) ke ~15% jawab Chinese bhasha me aa rahe (bekaar). Jab samay ho: PC script ke prompt me 'sirf JSON, English/Hinglish' joden ya model llama3.1:8b / qwen2.5:14b karein. -> 27 Dec: Claude ne GitHub wale prompt me 'sirf English/Hinglish' jod diya (PC script prompt GitHub se leti hai) aur Chinese jawab ab cloud robot nahi jodta. Tosif ko PC par kuch nahi karna; phir bhi Chinese aaye to hi model badalna.

- (28 Dec) Tosif HAA: GAPFADE stop entry+2% (engine.py) + M52 shadow paper (playbook_paper.yml MODE=M52 -> paper/m52_*, shuru 31 Dec signal). PREEX pehle se DIV_RUNUP me (10 Dec).

- (30 Dec raat deep, r524) Sawal: r318 paper (B52+SECTOR) abhi H13 roop hai; imaandar sector label par H13 ka holdout −1.1% nikla, H26+stop15 roop +6.0% (Nifty-gate se +4.5). Kya paper me H26+SL15 ki 'shadow' line jodein? (champion me nahi — r533 FAIL). GALTI bhi: r521 ka holdout 15% aaj ki Nifty500 list ki look-ahead se phoola tha.
