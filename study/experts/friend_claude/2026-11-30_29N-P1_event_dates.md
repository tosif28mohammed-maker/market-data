# 29N-P1 Event Dates Result

Compiled 2026-11-30. Labels: CONFIRMED = official source (Federal Reserve, RBI, NSE, Govt of India / Lok Sabha records). REPORTED = reliable news or a third-party compilation of official data. UNSURE = decision known but exact date not seen in a source. "not found" = not located, nothing filled in. Source fields hold one or more URLs separated by ";".

Conventions (read before joining):
- RBI `date` = announcement day (IST). `time_ist` 11:00 for pre-Oct-2016 scheduled reviews follows the RBI practice reported by Business Standard (decisions released at 11 am), individually confirmed for 2012-12-18. 14:30 = first MPC (Oct 2016). 11:45 confirmed from RBI notices for Jun, Aug and Oct 2019 and Feb 2020. Everything else "not found". Rows 2013-07-15 and 2013-10-07 are intermeeting MSF actions with repo unchanged; drop them if you only want repo decisions. Stance is normalized text; pre-MPC reviews had no formal stance label.
- FOMC `date_us` = statement release date (US Eastern). `next_india_session` = first regular NSE/BSE session strictly after `date_us` (every statement landed after the Indian close), computed from the exchange_calendars BSE calendar; muhurat-only days are flagged. Target before Dec 2008 is a single rate. `yes_released_with_minutes` = SEP existed but was published with the minutes about 3 weeks later (2008 to Jan 2011); dot plot starts Jan 2012. Unscheduled rows = calls, unscheduled meetings and notation votes that produced a public statement or press release. Surprise: `yes_intermeeting` for emergency moves, `no` only where a cited source says the move was expected, otherwise "unknown".
- Budget `market_open` for weekdays is checked against the exchange calendar; weekend special sessions come from NSE circulars or news.
- Nifty `month_end` = last regular trading day of the month. `method_note`: P/E moved to consolidated earnings effective 2021-03-31 (NSE Indices press release 23-Feb-2021, https://niftyindices.com/Press_Release/ind_prs23022021_1.pdf), so the Mar-2021 month-end value is already consolidated and standalone P/E is not published after 2021-03-30. P/B reportedly moved to consolidated book value effective 2023-09-29 (Angel One, REPORTED). Dec 2016 to Dec 2025 values are year-end readings from tapetide.com (which names NSE as its source); Mar 2021 P/E from marketcalls.in.

## rbi_policy.csv

```csv
date,time_ist,repo_change_bp,repo_rate,stance,surprise,label,source
2010-01-29,11:00,0,4.75,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=21997 (TQR 2009-10)
2010-03-19,not found,+25,5.00,n/a_pre_MPC,yes_offcycle,CONFIRMED,https://www.rbi.org.in/scripts/PublicationsView.aspx?id=20449;https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=22208 (intermeeting)
2010-04-20,11:00,+25,5.25,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/scripts/PublicationsView.aspx?id=20449 (Annual Policy 2010-11)
2010-07-02,not found,+25,5.50,n/a_pre_MPC,yes_offcycle,CONFIRMED,https://www.rbi.org.in/scripts/PublicationsView.aspx?id=20449 (intermeeting)
2010-07-27,11:00,+25,5.75,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/scripts/PublicationsView.aspx?id=20449 (FQR 2010-11)
2010-09-16,11:00,+25,6.00,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/scripts/PublicationsView.aspx?id=20449;https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=23134 (first MQR)
2010-11-02,11:00,+25,6.25,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/scripts/PublicationsView.aspx?id=20449 (SQR 2010-11)
2010-12-16,11:00,0,6.25,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=23589 (MQR)
2011-01-25,11:00,+25,6.50,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/scripts/PublicationsView.aspx?id=20449 (TQR 2010-11)
2011-03-17,11:00,+25,6.75,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/scripts/PublicationsView.aspx?id=20449 (MQR)
2011-05-03,11:00,+50,7.25,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/scripts/PublicationsView.aspx?id=20449;https://www.rbi.org.in/Scripts/Bs_ViewMonetaryCreditPolicy.aspx (Annual Policy 2011-12; repo becomes single policy rate)
2011-06-16,11:00,+25,7.50,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/scripts/PublicationsView.aspx?id=20449 (MQR)
2011-07-26,11:00,+50,8.00,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/scripts/PublicationsView.aspx?id=20449;https://www.rbi.org.in/Scripts/Bs_ViewMonetaryCreditPolicy.aspx (FQR 2011-12)
2011-09-16,11:00,+25,8.25,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/scripts/PublicationsView.aspx?id=20449 (MQR)
2011-10-25,11:00,+25,8.50,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/scripts/PublicationsView.aspx?id=20449 (SQR 2011-12)
2011-12-16,11:00,0,8.50,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=25602 (MQR)
2012-01-24,11:00,0,8.50,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/Scripts/Bs_ViewMonetaryCreditPolicy.aspx (TQR 2011-12; CRR cut)
2012-03-15,11:00,0,8.50,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=26124 (MQR)
2012-04-17,11:00,-50,8.00,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/scripts/PublicationsView.aspx?id=20449;https://www.rbi.org.in/Scripts/Bs_ViewMonetaryCreditPolicy.aspx (Annual Policy 2012-13)
2012-06-18,11:00,0,8.00,n/a_pre_MPC,unknown,CONFIRMED,https://rbi.org.in/Scripts/AnnualReportPublications.aspx?Id=1040;https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=26665 (MQR)
2012-07-31,11:00,0,8.00,n/a_pre_MPC,unknown,CONFIRMED,https://website.rbi.org.in/documents/87730/39710850/JUL1230FMP_12Q98AP.pdf (FQR 2012-13)
2012-09-17,11:00,0,8.00,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=27222 (MQR; CRR cut)
2012-10-30,11:00,0,8.00,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/Scripts/Bs_ViewMonetaryCreditPolicy.aspx (SQR 2012-13; CRR cut)
2012-12-18,11:00,0,8.00,n/a_pre_MPC,no,CONFIRMED,https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=27783;https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=27765;https://www.deccanherald.com/business/india-inc-asks-rbi-cut-2379705 (MQR)
2013-01-29,11:00,-25,7.75,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/scripts/PublicationsView.aspx?id=20449 (TQR 2012-13)
2013-03-19,11:00,-25,7.50,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/scripts/PublicationsView.aspx?id=20449;https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=28335 (MQR)
2013-05-03,11:00,-25,7.25,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/scripts/PublicationsView.aspx?id=20449;https://www.rbi.org.in/Scripts/Bs_ViewMonetaryCreditPolicy.aspx (Annual Policy 2013-14)
2013-06-17,11:00,0,7.25,n/a_pre_MPC,no,CONFIRMED,https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=28879;https://www.businesstoday.in/story/rbi-monetary-policy-review-june-17-no-rate-cut-inflation-woes/1/195877.html (MQR)
2013-07-15,not found,0,7.25,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/scripts/PublicationsView.aspx?id=20449 (intermeeting liquidity measure: MSF/Bank Rate raised to 10.25; repo unchanged)
2013-07-30,11:00,0,7.25,n/a_pre_MPC,unknown,CONFIRMED,https://website.rbi.org.in/documents/87730/39710918/IEPR205132795DC0111.pdf (FQR 2013-14)
2013-09-20,11:00,+25,7.50,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/scripts/PublicationsView.aspx?id=20449;https://www.rbi.org.in/Scripts/AnnualReportPublications.aspx?Id=1121 (MQR; MSF cut to 9.50)
2013-10-07,not found,0,7.50,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/scripts/PublicationsView.aspx?id=20449 (intermeeting: MSF/Bank Rate cut to 9.00; repo unchanged)
2013-10-29,11:00,+25,7.75,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/scripts/PublicationsView.aspx?id=20449 (SQR 2013-14)
2013-12-18,11:00,0,7.75,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=30209 (MQR)
2014-01-28,11:00,+25,8.00,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/scripts/PublicationsView.aspx?id=20449 (TQR 2013-14)
2014-04-01,11:00,0,8.00,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/Scripts/AnnualReportPublications.aspx?Id=1121 (1st bi-monthly 2014-15)
2014-06-03,11:00,0,8.00,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/Scripts/AnnualReportPublications.aspx?Id=1121;https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=31329 (2nd bi-monthly)
2014-08-05,11:00,0,8.00,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=31773 (3rd bi-monthly)
2014-09-30,11:00,0,8.00,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=31773;https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=32197 (4th bi-monthly)
2014-12-02,11:00,0,8.00,n/a_pre_MPC,unknown,CONFIRMED,https://website.rbi.org.in/documents/87730/39710918/IEPRFB6CBBBDB8FDFL.pdf (5th bi-monthly)
2015-01-15,not found,-25,7.75,n/a_pre_MPC,yes_offcycle,CONFIRMED,https://www.rbi.org.in/scripts/PublicationsView.aspx?id=20449;https://rbi.org.in/Scripts/AnnualReportPublications.aspx?Id=1149 (intermeeting)
2015-02-03,11:00,0,7.75,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=33372 (6th bi-monthly 2014-15)
2015-03-04,not found,-25,7.50,n/a_pre_MPC,yes_offcycle,CONFIRMED,https://www.rbi.org.in/scripts/PublicationsView.aspx?id=20449;https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=33372 (intermeeting)
2015-04-07,11:00,0,7.50,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=33628 (1st bi-monthly 2015-16)
2015-06-02,11:00,-25,7.25,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/scripts/PublicationsView.aspx?id=20449;https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=34073 (2nd bi-monthly)
2015-08-04,11:00,0,7.25,n/a_pre_MPC,unknown,CONFIRMED,https://website.rbi.org.in/documents/87730/39710918/IP297df44db097aa546289181c0617ad4ed14.pdf (3rd bi-monthly)
2015-09-29,11:00,-50,6.75,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/scripts/PublicationsView.aspx?id=20449 (4th bi-monthly)
2015-12-01,11:00,0,6.75,n/a_pre_MPC,unknown,UNSURE,https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=35595 (5th bi-monthly Dec 2015; decision confirmed but exact day not seen in source)
2016-02-02,11:00,0,6.75,n/a_pre_MPC,no,CONFIRMED,https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=36124;https://www.business-standard.com/article/economy-policy/rbi-keeps-repo-rate-unchanged-at-6-75-116020200231_1.html (6th bi-monthly)
2016-04-05,11:00,-25,6.50,n/a_pre_MPC,unknown,CONFIRMED,https://www.rbi.org.in/scripts/PublicationsView.aspx?id=20449 (1st bi-monthly 2016-17)
2016-06-07,11:00,0,6.50,n/a_pre_MPC,unknown,UNSURE,https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=37734 (2nd bi-monthly June 2016 referenced; exact day not seen in source)
2016-08-09,11:00,0,6.50,n/a_pre_MPC,no,CONFIRMED,https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=37734;https://www.business-standard.com/article/economy-policy/rbi-advisory-panel-suggested-status-quo-on-policy-116083100957_1.html (3rd bi-monthly)
2016-10-04,14:30,-25,6.25,accommodative,unknown,CONFIRMED,https://rbi.org.in/Scripts/PublicationsView.aspx?id=20344;https://rbi.org.in/scripts/BS_ViewBulletin.aspx?Id=16504;https://pressreader.com/india/business-standard/20161001/281487865842883 (MPC #1)
2016-12-07,not found,0,6.25,accommodative,unknown,CONFIRMED,https://rbi.org.in/Scripts/PublicationsView.aspx?id=20344
2017-02-08,not found,0,6.25,neutral,unknown,CONFIRMED,https://rbi.org.in/Scripts/PublicationsView.aspx?id=20344
2017-04-06,not found,0,6.25,neutral,unknown,CONFIRMED,https://rbi.org.in/Scripts/PublicationsView.aspx?id=20344
2017-06-07,not found,0,6.25,neutral,unknown,CONFIRMED,https://rbi.org.in/Scripts/PublicationsView.aspx?id=20344
2017-08-02,not found,-25,6.00,neutral,unknown,CONFIRMED,https://rbi.org.in/Scripts/PublicationsView.aspx?id=20344;https://rbi.org.in/Scripts/PublicationsView.aspx?id=23217
2017-10-04,not found,0,6.00,neutral,unknown,CONFIRMED,https://rbi.org.in/Scripts/PublicationsView.aspx?id=20344
2017-12-06,not found,0,6.00,neutral,unknown,CONFIRMED,https://rbi.org.in/Scripts/PublicationsView.aspx?id=20344
2018-02-07,not found,0,6.00,neutral,unknown,CONFIRMED,https://rbi.org.in/Scripts/PublicationsView.aspx?id=20344
2018-04-05,not found,0,6.00,neutral,unknown,CONFIRMED,https://rbi.org.in/Scripts/PublicationsView.aspx?id=20344
2018-06-06,not found,+25,6.25,neutral,unknown,CONFIRMED,https://rbi.org.in/Scripts/PublicationsView.aspx?id=20344;https://rbi.org.in/Scripts/PublicationsView.aspx?id=23217
2018-08-01,not found,+25,6.50,neutral,unknown,CONFIRMED,https://rbi.org.in/Scripts/PublicationsView.aspx?id=20344;https://rbi.org.in/Scripts/PublicationsView.aspx?id=23217
2018-10-05,not found,0,6.50,calibrated_tightening,unknown,CONFIRMED,https://rbi.org.in/Scripts/PublicationsView.aspx?id=20344
2018-12-05,not found,0,6.50,calibrated_tightening,unknown,CONFIRMED,https://rbi.org.in/Scripts/PublicationsView.aspx?id=20344
2019-02-07,not found,-25,6.25,neutral,unknown,CONFIRMED,https://rbi.org.in/Scripts/PublicationsView.aspx?id=20344;https://rbi.org.in/Scripts/PublicationsView.aspx?id=23217
2019-04-04,not found,-25,6.00,neutral,unknown,CONFIRMED,https://rbi.org.in/Scripts/PublicationsView.aspx?id=20344;https://rbi.org.in/Scripts/PublicationsView.aspx?id=23217
2019-06-06,11:45,-25,5.75,accommodative,unknown,CONFIRMED,https://rbi.org.in/Scripts/PublicationsView.aspx?id=20344;https://website.rbi.org.in/documents/87730/39710918/PR2839885d6efa6f404d709d347ef21e47d9ce.pdf
2019-08-07,11:45,-35,5.40,accommodative,unknown,CONFIRMED,https://rbi.org.in/Scripts/PublicationsView.aspx?id=20344;https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=47782
2019-10-04,11:45,-25,5.15,accommodative,unknown,CONFIRMED,https://rbi.org.in/Scripts/PublicationsView.aspx?id=20344;https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=48272
2019-12-05,not found,0,5.15,accommodative,unknown,CONFIRMED,https://rbi.org.in/Scripts/PublicationsView.aspx?id=20344
2020-02-06,11:45,0,5.15,accommodative,unknown,CONFIRMED,https://rbi.org.in/Scripts/PublicationsView.aspx?id=20344;https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=49314
2020-03-27,not found,-75,4.40,accommodative,yes_offcycle,CONFIRMED,https://rbi.org.in/Scripts/PublicationsView.aspx?id=20344;https://www.rbi.org.in/scripts/PublicationsView.aspx?id=20449 (meeting advanced; held Mar 24/26/27)
2020-05-22,not found,-40,4.00,accommodative,yes_offcycle,CONFIRMED,https://www.rbi.org.in/scripts/PublicationsView.aspx?id=20449 (off-cycle)
2020-08-06,not found,0,4.00,accommodative,unknown,CONFIRMED,https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=50175
2020-10-09,not found,0,4.00,accommodative,unknown,CONFIRMED,https://www.rbi.org.in/commonperson/English/scripts/PressReleases.aspx?Id=3255;https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=50560 (rescheduled from Sep 29-Oct 1)
2020-12-04,not found,0,4.00,accommodative,unknown,CONFIRMED,https://www.rbi.org.in/commonperson/english/scripts/PressReleases.aspx?Id=3273
2021-02-05,not found,0,4.00,accommodative,unknown,CONFIRMED,https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=51077
2021-04-07,not found,0,4.00,accommodative,unknown,CONFIRMED,https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=51381
2021-06-04,not found,0,4.00,accommodative,unknown,CONFIRMED,https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=51350 (schedule Jun 2-4)
2021-08-06,not found,0,4.00,accommodative,unknown,CONFIRMED,https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=51350 (schedule Aug 4-6)
2021-10-08,not found,0,4.00,accommodative,unknown,CONFIRMED,https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=51350;https://static.pib.gov.in/WriteReadData/userfiles/PIB%20Mumbai/RBI%201.PDF
2021-12-08,not found,0,4.00,accommodative,unknown,CONFIRMED,https://static.pib.gov.in/WriteReadData/userfiles/PIB%20Mumbai/RBI%201.PDF
2022-02-10,not found,0,4.00,accommodative,unknown,CONFIRMED,https://www.rbi.org.in/Scripts/BS_ViewBulletin.aspx?Id=20809 (rescheduled from Feb 7-9)
2022-04-08,not found,0,4.00,remain_accommodative_while_focusing_on_withdrawal,unknown,CONFIRMED,https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=53537 (SDF introduced at 3.75)
2022-05-04,not found,+40,4.40,remain_accommodative_while_focusing_on_withdrawal,yes_offcycle,CONFIRMED,https://rbi.org.in/Scripts/PublicationsView.aspx?id=23217;https://www.rbi.org.in/commonperson/English/scripts/PressReleases.aspx?Id=3358 (off-cycle May 2 and 4)
2022-06-08,not found,+50,4.90,withdrawal_of_accommodation,unknown,CONFIRMED,https://rbi.org.in/Scripts/PublicationsView.aspx?id=23217
2022-08-05,not found,+50,5.40,withdrawal_of_accommodation,unknown,CONFIRMED,https://rbi.org.in/Scripts/PublicationsView.aspx?id=23217
2022-09-30,not found,+50,5.90,withdrawal_of_accommodation,unknown,CONFIRMED,https://rbi.org.in/Scripts/PublicationsView.aspx?id=23217
2022-11-03,not found,no_rate_decision,5.90,n/a,n/a,UNSURE,not verified in this pass (additional MPC meeting under RBI Act s.45ZN to draft report on missed inflation target)
2022-12-07,not found,+35,6.25,withdrawal_of_accommodation,unknown,CONFIRMED,https://rbi.org.in/Scripts/PublicationsView.aspx?id=23217
2023-02-08,not found,+25,6.50,withdrawal_of_accommodation,unknown,CONFIRMED,https://rbi.org.in/Scripts/PublicationsView.aspx?id=23217
2023-04-06,not found,0,6.50,withdrawal_of_accommodation,unknown,CONFIRMED,https://www.rbi.org.in/Scripts/BS_ViewBulletin.aspx?Id=21726;https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=55538
2023-06-08,not found,0,6.50,withdrawal_of_accommodation,unknown,CONFIRMED,https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=55814
2023-08-10,not found,0,6.50,withdrawal_of_accommodation,unknown,CONFIRMED,https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=56252
2023-10-06,not found,0,6.50,withdrawal_of_accommodation,unknown,CONFIRMED,https://rbi.org.in/Scripts/BS_ViewBulletin.aspx?Id=22118
2023-12-08,not found,0,6.50,withdrawal_of_accommodation,unknown,CONFIRMED,https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=56887
2024-02-08,not found,0,6.50,withdrawal_of_accommodation,unknown,CONFIRMED,https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=57275
2024-04-05,not found,0,6.50,withdrawal_of_accommodation,unknown,CONFIRMED,https://www.rbi.org.in/Scripts/BS_ViewBulletin.aspx?Id=22515
2024-06-07,not found,0,6.50,withdrawal_of_accommodation,unknown,CONFIRMED,https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=58136
2024-08-08,not found,0,6.50,withdrawal_of_accommodation,unknown,CONFIRMED,https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=58545
2024-10-09,not found,0,6.50,neutral,unknown,CONFIRMED,https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=58958
2024-12-06,not found,0,6.50,neutral,unknown,CONFIRMED,https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=59244 (CRR cut)
2025-02-07,not found,-25,6.25,neutral,unknown,CONFIRMED,https://rbi.org.in/Scripts/PublicationsView.aspx?id=23217;https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=59818
2025-04-09,not found,-25,6.00,accommodative,unknown,CONFIRMED,https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=60279 (stance changed from neutral)
2025-06-06,not found,-50,5.50,neutral,unknown,CONFIRMED,https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=60686 (CRR cut)
2025-08-06,not found,0,5.50,neutral,unknown,CONFIRMED,https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=60612 (rescheduled to Aug 4-6)
2025-10-01,not found,0,5.50,neutral,unknown,CONFIRMED,https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=61433
2025-12-05,not found,-25,5.25,neutral,unknown,CONFIRMED,https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=61856
2026-02-06,not found,0,5.25,neutral,unknown,CONFIRMED,https://www.rbi.org.in/scripts/FS_PressRelease.aspx?prid=62169
2026-04-08,not found,0,5.25,neutral,unknown,CONFIRMED,https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=62514;https://rbidocs.rbi.org.in/rdocs/PressRelease/PDFs/PR121405ABA7B50F645B68B30FB90F609D8C2.PDF
2026-06-05,not found,0,5.25,neutral,unknown,CONFIRMED,https://rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=62974
2026-08-05,not found,0,5.25,neutral,no,CONFIRMED,https://rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=63287;https://www.business-standard.com/opinion/columns/status-quo-policy-rate-hike-may-still-not-be-on-the-cards-this-year-126080501520_1.html
2026-10-07,not found,+25,5.50,calibrated_tightening,unknown,CONFIRMED,https://rbi.org.in/scriptS/BS_PressReleaseDisplay.aspx?prid=63742;https://rbi.org.in/ScriptS/BS_ViewBulletin.aspx?Id=24511
2026-12-04,not found,pending_scheduled,pending,pending,pending,CONFIRMED,https://rbi.org.in/scriptS/BS_PressReleaseDisplay.aspx?prid=63742 (next meeting scheduled Dec 2-4 2026)
```

## fomc.csv

```csv
date_us,next_india_session,change_bp,target_range,sep_meeting,unscheduled,surprise,label,source
2008-01-22,2008-01-23,-75,3.50,no,yes_confcall_2008-01-21,yes_intermeeting,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2008.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2008-01-30,2008-01-31,-50,3.00,yes_released_with_minutes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2008.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2008-03-11,2008-03-12,0,3.00,no,yes_confcall_2008-03-10_liquidity_statement,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2008.htm
2008-03-18,2008-03-19,-75,2.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2008.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2008-04-30,2008-05-02,-25,2.00,yes_released_with_minutes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2008.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2008-06-25,2008-06-26,0,2.00,yes_released_with_minutes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2008.htm
2008-08-05,2008-08-06,0,2.00,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2008.htm
2008-09-16,2008-09-17,0,2.00,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2008.htm
2008-10-08,2008-10-10,-50,1.50,no,yes_confcall_2008-10-07_coordinated_cut,yes_intermeeting,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2008.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2008-10-29,2008-10-31,-50,1.00,yes_released_with_minutes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2008.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2008-12-16,2008-12-17,-75_to_-100,0.00-0.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2008.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2009-01-28,2009-01-29,0,0.00-0.25,yes_released_with_minutes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2009.htm
2009-03-18,2009-03-19,0,0.00-0.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2009.htm
2009-04-29,2009-05-04,0,0.00-0.25,yes_released_with_minutes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2009.htm
2009-06-24,2009-06-25,0,0.00-0.25,yes_released_with_minutes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2009.htm
2009-08-12,2009-08-13,0,0.00-0.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2009.htm
2009-09-23,2009-09-24,0,0.00-0.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2009.htm
2009-11-04,2009-11-05,0,0.00-0.25,yes_released_with_minutes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2009.htm
2009-12-16,2009-12-17,0,0.00-0.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2009.htm
2010-01-27,2010-01-28,0,0.00-0.25,yes_released_with_minutes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2010.htm
2010-03-16,2010-03-17,0,0.00-0.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2010.htm
2010-04-28,2010-04-29,0,0.00-0.25,yes_released_with_minutes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2010.htm
2010-05-09,2010-05-10,0,0.00-0.25,no,yes_confcall_sunday_swap_lines,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2010.htm
2010-06-23,2010-06-24,0,0.00-0.25,yes_released_with_minutes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2010.htm
2010-08-10,2010-08-11,0,0.00-0.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2010.htm
2010-09-21,2010-09-22,0,0.00-0.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2010.htm
2010-11-03,2010-11-04,0,0.00-0.25,yes_released_with_minutes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2010.htm
2010-12-14,2010-12-15,0,0.00-0.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2010.htm
2011-01-26,2011-01-27,0,0.00-0.25,yes_released_with_minutes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2011.htm
2011-03-15,2011-03-16,0,0.00-0.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2011.htm
2011-04-27,2011-04-28,0,0.00-0.25,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2011.htm
2011-06-22,2011-06-23,0,0.00-0.25,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2011.htm
2011-08-09,2011-08-10,0,0.00-0.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2011.htm
2011-09-21,2011-09-22,0,0.00-0.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2011.htm
2011-11-02,2011-11-03,0,0.00-0.25,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2011.htm
2011-12-13,2011-12-14,0,0.00-0.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2011.htm
2012-01-25,2012-01-27,0,0.00-0.25,yes_first_dot_plot,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2012.htm
2012-03-13,2012-03-14,0,0.00-0.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2012.htm
2012-04-25,2012-04-26,0,0.00-0.25,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2012.htm
2012-06-20,2012-06-21,0,0.00-0.25,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2012.htm
2012-08-01,2012-08-02,0,0.00-0.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2012.htm
2012-09-13,2012-09-14,0,0.00-0.25,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2012.htm
2012-10-24,2012-10-25,0,0.00-0.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2012.htm
2012-12-12,2012-12-13,0,0.00-0.25,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2012.htm
2013-01-30,2013-01-31,0,0.00-0.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2013.htm
2013-03-20,2013-03-21,0,0.00-0.25,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2013.htm
2013-05-01,2013-05-02,0,0.00-0.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2013.htm
2013-06-19,2013-06-20,0,0.00-0.25,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2013.htm
2013-07-31,2013-08-01,0,0.00-0.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2013.htm
2013-09-18,2013-09-19,0,0.00-0.25,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2013.htm
2013-10-30,2013-10-31,0,0.00-0.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2013.htm
2013-12-18,2013-12-19,0,0.00-0.25,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2013.htm
2014-01-29,2014-01-30,0,0.00-0.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2014.htm
2014-03-19,2014-03-20,0,0.00-0.25,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2014.htm
2014-04-30,2014-05-02,0,0.00-0.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2014.htm
2014-06-18,2014-06-19,0,0.00-0.25,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2014.htm
2014-07-30,2014-07-31,0,0.00-0.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2014.htm
2014-09-17,2014-09-18,0,0.00-0.25,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2014.htm
2014-10-29,2014-10-30,0,0.00-0.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2014.htm
2014-12-17,2014-12-18,0,0.00-0.25,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2014.htm
2015-01-28,2015-01-29,0,0.00-0.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2015.htm
2015-03-18,2015-03-19,0,0.00-0.25,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2015.htm
2015-04-29,2015-04-30,0,0.00-0.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2015.htm
2015-06-17,2015-06-18,0,0.00-0.25,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2015.htm
2015-07-29,2015-07-30,0,0.00-0.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2015.htm
2015-09-17,2015-09-18,0,0.00-0.25,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2015.htm
2015-10-28,2015-10-29,0,0.00-0.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2015.htm
2015-12-16,2015-12-17,+25,0.25-0.50,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2015.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2016-01-27,2016-01-28,0,0.25-0.50,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2016.htm
2016-03-16,2016-03-17,0,0.25-0.50,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2016.htm
2016-04-27,2016-04-28,0,0.25-0.50,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2016.htm
2016-06-15,2016-06-16,0,0.25-0.50,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2016.htm
2016-07-27,2016-07-28,0,0.25-0.50,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2016.htm
2016-09-21,2016-09-22,0,0.25-0.50,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2016.htm
2016-11-02,2016-11-03,0,0.25-0.50,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2016.htm
2016-12-14,2016-12-15,+25,0.50-0.75,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2016.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2017-02-01,2017-02-02,0,0.50-0.75,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2017.htm
2017-03-15,2017-03-16,+25,0.75-1.00,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2017.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2017-05-03,2017-05-04,0,0.75-1.00,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2017.htm
2017-06-14,2017-06-15,+25,1.00-1.25,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2017.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2017-07-26,2017-07-27,0,1.00-1.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2017.htm
2017-09-20,2017-09-21,0,1.00-1.25,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2017.htm
2017-11-01,2017-11-02,0,1.00-1.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2017.htm
2017-12-13,2017-12-14,+25,1.25-1.50,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2017.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2018-01-31,2018-02-01,0,1.25-1.50,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2018.htm
2018-03-21,2018-03-22,+25,1.50-1.75,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2018.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2018-05-02,2018-05-03,0,1.50-1.75,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2018.htm
2018-06-13,2018-06-14,+25,1.75-2.00,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2018.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2018-08-01,2018-08-02,0,1.75-2.00,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2018.htm
2018-09-26,2018-09-27,+25,2.00-2.25,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2018.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2018-11-08,2018-11-09,0,2.00-2.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2018.htm
2018-12-19,2018-12-20,+25,2.25-2.50,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2018.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2019-01-30,2019-01-31,0,2.25-2.50,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2019.htm
2019-03-20,2019-03-22,0,2.25-2.50,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2019.htm
2019-05-01,2019-05-02,0,2.25-2.50,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2019.htm
2019-06-19,2019-06-20,0,2.25-2.50,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2019.htm
2019-07-31,2019-08-01,-25,2.00-2.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2019.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2019-09-18,2019-09-19,-25,1.75-2.00,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2019.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2019-10-11,2019-10-14,0,1.75-2.00,no,yes_unscheduled_2019-10-04_statement_released_2019-10-11,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2019.htm
2019-10-30,2019-10-31,-25,1.50-1.75,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2019.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2019-12-11,2019-12-12,0,1.50-1.75,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2019.htm
2020-01-29,2020-01-30,0,1.50-1.75,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2020.htm
2020-03-03,2020-03-04,-50,1.00-1.25,no,yes_unscheduled_meeting_2020-03-02,yes_intermeeting,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2020.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2020-03-15,2020-03-16,-100,0.00-0.25,no,yes_unscheduled_sunday_replaced_cancelled_mar17-18,yes_intermeeting,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2020.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2020-03-19,2020-03-20,0,0.00-0.25,no,yes_notation_vote_press_release_swap_lines,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2020.htm
2020-03-23,2020-03-24,0,0.00-0.25,no,yes_notation_vote_statement_asset_purchases,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2020.htm
2020-03-31,2020-04-01,0,0.00-0.25,no,yes_notation_vote_press_release_FIMA_repo,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2020.htm
2020-04-29,2020-04-30,0,0.00-0.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2020.htm
2020-06-10,2020-06-11,0,0.00-0.25,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2020.htm
2020-07-29,2020-07-30,0,0.00-0.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2020.htm
2020-08-27,2020-08-28,0,0.00-0.25,no,yes_notation_vote_longer_run_strategy_statement,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2020.htm
2020-09-16,2020-09-17,0,0.00-0.25,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2020.htm
2020-11-05,2020-11-06,0,0.00-0.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2020.htm
2020-12-16,2020-12-17,0,0.00-0.25,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomchistorical2020.htm
2021-01-27,2021-01-28,0,0.00-0.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
2021-03-17,2021-03-18,0,0.00-0.25,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
2021-04-28,2021-04-29,0,0.00-0.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
2021-06-16,2021-06-17,0,0.00-0.25,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
2021-07-28,2021-07-29,0,0.00-0.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
2021-09-22,2021-09-23,0,0.00-0.25,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
2021-11-03,2021-11-08(muhurat_only_2021-11-04),0,0.00-0.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
2021-12-15,2021-12-16,0,0.00-0.25,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
2022-01-26,2022-01-27,0,0.00-0.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
2022-03-16,2022-03-17,+25,0.25-0.50,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2022-05-04,2022-05-05,+50,0.75-1.00,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2022-06-15,2022-06-16,+75,1.50-1.75,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2022-07-27,2022-07-28,+75,2.25-2.50,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2022-09-21,2022-09-22,+75,3.00-3.25,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2022-11-02,2022-11-03,+75,3.75-4.00,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2022-12-14,2022-12-15,+50,4.25-4.50,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2023-02-01,2023-02-02,+25,4.50-4.75,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2023-03-22,2023-03-23,+25,4.75-5.00,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2023-05-03,2023-05-04,+25,5.00-5.25,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2023-06-14,2023-06-15,0,5.00-5.25,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
2023-07-26,2023-07-27,+25,5.25-5.50,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2023-09-20,2023-09-21,0,5.25-5.50,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
2023-11-01,2023-11-02,0,5.25-5.50,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
2023-12-13,2023-12-14,0,5.25-5.50,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
2024-01-31,2024-02-01,0,5.25-5.50,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
2024-03-20,2024-03-21,0,5.25-5.50,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
2024-05-01,2024-05-02,0,5.25-5.50,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
2024-06-12,2024-06-13,0,5.25-5.50,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
2024-07-31,2024-08-01,0,5.25-5.50,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
2024-09-18,2024-09-19,-50,4.75-5.00,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2024-11-07,2024-11-08,-25,4.50-4.75,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2024-12-18,2024-12-19,-25,4.25-4.50,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2025-01-29,2025-01-30,0,4.25-4.50,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
2025-03-19,2025-03-20,0,4.25-4.50,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
2025-05-07,2025-05-08,0,4.25-4.50,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
2025-06-18,2025-06-19,0,4.25-4.50,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
2025-07-30,2025-07-31,0,4.25-4.50,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
2025-08-22,2025-08-25,0,4.25-4.50,no,yes_notation_vote_longer_run_strategy_statement,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
2025-09-17,2025-09-18,-25,4.00-4.25,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2025-10-29,2025-10-30,-25,3.75-4.00,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2025-12-10,2025-12-11,-25,3.50-3.75,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm
2026-01-28,2026-01-29,0,3.50-3.75,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
2026-03-18,2026-03-19,0,3.50-3.75,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
2026-04-29,2026-04-30,0,3.50-3.75,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
2026-06-17,2026-06-18,0,3.50-3.75,yes,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
2026-07-29,2026-07-30,0,3.50-3.75,no,no,no,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm;https://tradingeconomics.com/united-states/interest-rate/news/584300
2026-09-16,2026-09-17,+25,3.75-4.00,yes,no,no,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm;https://www.federalreserve.gov/monetarypolicy/openmarket.htm;https://federalreserve.gov/newsevents/pressreleases/monetary20260916a.htm;https://tradingeconomics.com/united-states/interest-rate/news/584300
2026-10-28,2026-10-29,0,3.75-4.00,no,no,unknown,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm;https://federalreserve.gov/newsevents/pressreleases/monetary20261028a.htm
2026-12-09,2026-12-10_expected,pending_scheduled,pending,yes,no,pending,CONFIRMED,https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
```

## budget.csv

```csv
date,type,market_open,label,source
2005-02-28,full,yes,CONFIRMED,https://www.indiabudget.gov.in/budget_archive/ub2005-06/bs/speecha.htm
2006-02-28,full,yes,CONFIRMED,https://www.indiabudget.gov.in/budget_archive/ub2006-07/bs/speecha.htm
2007-02-28,full,yes,CONFIRMED,https://www.indiabudget.gov.in/budget_archive/ub2007-08/bs/speecha.htm
2008-02-29,full,yes,CONFIRMED,https://eparlib.nic.in/bitstream/123456789/785506/1/lsd_14_13_29-02-2008.pdf;https://www.incometaxindia.gov.in/w/budget-speech-192
2009-02-16,interim,yes,CONFIRMED,https://www.indiabudget.gov.in/budget_archive/ub2009-10(I)/bs/speecha.htm
2009-07-06,full,yes,CONFIRMED,https://www.indiabudget.gov.in/budget_archive/ub2009-10/bs/speecha.htm
2010-02-26,full,yes,CONFIRMED,https://www.indiabudget.gov.in/budget_archive/ub2010-11/bs/speecha.htm
2011-02-28,full,yes,REPORTED,https://www.businesstoday.in/photoplay/finance-ministers-and-budget-2011/1/151.html
2012-03-16,full,yes,REPORTED,https://www.businesstoday.in/photoplay/finance-ministers-and-budget-2011/1/151.html
2013-02-28,full,yes,REPORTED,https://www.businesstoday.in/photoplay/finance-ministers-and-budget-2011/1/151.html
2014-02-17,interim,yes,REPORTED,https://www.business-standard.com/budget/archives-speech-finance-bills
2014-07-10,full,yes,REPORTED,https://www.business-standard.com/budget/archives-speech-finance-bills
2015-02-28,full,yes_special_saturday_session,REPORTED,https://www.business-standard.com/budget/archives-speech-finance-bills;https://kashmirlife.net/sensex-gave-positive-returns-in-7-out-of-14-budget-presentation-days-since-2014-381598/
2016-02-29,full,yes,REPORTED,https://www.business-standard.com/budget/archives-speech-finance-bills
2017-02-01,full,yes,REPORTED,https://www.business-standard.com/budget/archives-speech-finance-bills
2018-02-01,full,yes,REPORTED,https://www.business-standard.com/budget/archives-speech-finance-bills
2019-02-01,interim,yes,REPORTED,https://www.business-standard.com/budget/archives-speech-finance-bills
2019-07-05,full,yes,REPORTED,https://www.business-standard.com/budget/archives-speech-finance-bills
2020-02-01,full,yes_special_saturday_session,REPORTED,https://www.business-standard.com/budget/archives-speech-finance-bills;https://kashmirlife.net/sensex-gave-positive-returns-in-7-out-of-14-budget-presentation-days-since-2014-381598/
2021-02-01,full,yes,REPORTED,https://www.business-standard.com/budget/archives-speech-finance-bills
2022-02-01,full,yes,REPORTED,https://www.business-standard.com/budget/archives-speech-finance-bills
2023-02-01,full,yes,REPORTED,https://www.business-standard.com/budget/archives-speech-finance-bills
2024-02-01,interim,yes,REPORTED,https://www.business-standard.com/budget/archives-speech-finance-bills
2024-07-23,full,yes,REPORTED,https://www.business-standard.com/budget/archives-speech-finance-bills
2025-02-01,full,yes_special_saturday_session,REPORTED,https://www.business-standard.com/budget/archives-speech-finance-bills;https://www.taxtmi.com/news?id=32511
2026-02-01,full,yes_special_sunday_session,CONFIRMED,https://nsearchives.nseindia.com/content/circulars/CMTR72349.pdf;https://www.business-standard.com/budget/archives-speech-finance-bills
```

## nifty_valuation.csv

```csv
month_end,pe,pb,div_yield,method_note,label,source
2000-01-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2000-02-29,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2000-03-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2000-04-28,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2000-05-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2000-06-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2000-07-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2000-08-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2000-09-29,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2000-10-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2000-11-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2000-12-29,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2001-01-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2001-02-28,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2001-03-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2001-04-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2001-05-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2001-06-29,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2001-07-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2001-08-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2001-09-28,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2001-10-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2001-11-28,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2001-12-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2002-01-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2002-02-28,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2002-03-28,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2002-04-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2002-05-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2002-06-28,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2002-07-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2002-08-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2002-09-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2002-10-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2002-11-29,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2002-12-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2003-01-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2003-02-28,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2003-03-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2003-04-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2003-05-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2003-06-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2003-07-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2003-08-29,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2003-09-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2003-10-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2003-11-28,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2003-12-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2004-01-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2004-02-27,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2004-03-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2004-04-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2004-05-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2004-06-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2004-07-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2004-08-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2004-09-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2004-10-29,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2004-11-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2004-12-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2005-01-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2005-02-28,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2005-03-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2005-04-29,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2005-05-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2005-06-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2005-07-29,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2005-08-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2005-09-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2005-10-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2005-11-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2005-12-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2006-01-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2006-02-28,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2006-03-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2006-04-28,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2006-05-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2006-06-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2006-07-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2006-08-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2006-09-29,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2006-10-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2006-11-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2006-12-29,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2007-01-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2007-02-28,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2007-03-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2007-04-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2007-05-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2007-06-29,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2007-07-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2007-08-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2007-09-28,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2007-10-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2007-11-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2007-12-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2008-01-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2008-02-29,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2008-03-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2008-04-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2008-05-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2008-06-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2008-07-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2008-08-29,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2008-09-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2008-10-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2008-11-28,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2008-12-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2009-01-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2009-02-27,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2009-03-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2009-04-29,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2009-05-29,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2009-06-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2009-07-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2009-08-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2009-09-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2009-10-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2009-11-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2009-12-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2010-01-29,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2010-02-26,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2010-03-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2010-04-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2010-05-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2010-06-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2010-07-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2010-08-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2010-09-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2010-10-29,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2010-11-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2010-12-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2011-01-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2011-02-28,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2011-03-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2011-04-29,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2011-05-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2011-06-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2011-07-29,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2011-08-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2011-09-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2011-10-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2011-11-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2011-12-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2012-01-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2012-02-29,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2012-03-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2012-04-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2012-05-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2012-06-29,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2012-07-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2012-08-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2012-09-28,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2012-10-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2012-11-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2012-12-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2013-01-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2013-02-28,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2013-03-28,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2013-04-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2013-05-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2013-06-28,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2013-07-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2013-08-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2013-09-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2013-10-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2013-11-29,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2013-12-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2014-01-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2014-02-28,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2014-03-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2014-04-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2014-05-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2014-06-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2014-07-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2014-08-28,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2014-09-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2014-10-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2014-11-28,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2014-12-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2015-01-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2015-02-27,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2015-03-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2015-04-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2015-05-29,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2015-06-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2015-07-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2015-08-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2015-09-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2015-10-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2015-11-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2015-12-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2016-01-29,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2016-02-29,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2016-03-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2016-04-29,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2016-05-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2016-06-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2016-07-29,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2016-08-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2016-09-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2016-10-28,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2016-11-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2016-12-30,21.93,3.10,1.35,PE_standalone;PB_standalone,REPORTED,https://tapetide.com/insight/market-valuation/nifty-pe-ratio-history
2017-01-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2017-02-28,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2017-03-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2017-04-28,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2017-05-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2017-06-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2017-07-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2017-08-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2017-09-29,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2017-10-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2017-11-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2017-12-29,26.92,3.55,1.08,PE_standalone;PB_standalone,REPORTED,https://tapetide.com/insight/market-valuation/nifty-pe-ratio-history
2018-01-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2018-02-28,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2018-03-28,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2018-04-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2018-05-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2018-06-29,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2018-07-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2018-08-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2018-09-28,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2018-10-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2018-11-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2018-12-31,26.17,3.38,1.24,PE_standalone;PB_standalone,REPORTED,https://tapetide.com/insight/market-valuation/nifty-pe-ratio-history
2019-01-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2019-02-28,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2019-03-29,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2019-04-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2019-05-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2019-06-28,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2019-07-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2019-08-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2019-09-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2019-10-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2019-11-29,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2019-12-31,28.30,3.75,1.24,PE_standalone;PB_standalone,REPORTED,https://tapetide.com/insight/market-valuation/nifty-pe-ratio-history
2020-01-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2020-02-28,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2020-03-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2020-04-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2020-05-29,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2020-06-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2020-07-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2020-08-31,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2020-09-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2020-10-30,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2020-11-27,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2020-12-31,38.45,3.96,1.14,PE_standalone;PB_standalone,REPORTED,https://tapetide.com/insight/market-valuation/nifty-pe-ratio-history
2021-01-29,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2021-02-26,not found,not found,not found,PE_standalone;PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2021-03-31,33.20,not found,not found,PE_consolidated(from 2021-03-31);PB_standalone,REPORTED,https://www.marketcalls.in/?p=92890
2021-04-30,not found,not found,not found,PE_consolidated(from 2021-03-31);PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2021-05-31,not found,not found,not found,PE_consolidated(from 2021-03-31);PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2021-06-30,not found,not found,not found,PE_consolidated(from 2021-03-31);PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2021-07-30,not found,not found,not found,PE_consolidated(from 2021-03-31);PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2021-08-31,not found,not found,not found,PE_consolidated(from 2021-03-31);PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2021-09-30,not found,not found,not found,PE_consolidated(from 2021-03-31);PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2021-10-29,not found,not found,not found,PE_consolidated(from 2021-03-31);PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2021-11-30,not found,not found,not found,PE_consolidated(from 2021-03-31);PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2021-12-31,24.11,4.37,1.19,PE_consolidated(from 2021-03-31);PB_standalone,REPORTED,https://tapetide.com/insight/market-valuation/nifty-pe-ratio-history
2022-01-31,not found,not found,not found,PE_consolidated(from 2021-03-31);PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2022-02-28,not found,not found,not found,PE_consolidated(from 2021-03-31);PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2022-03-31,not found,not found,not found,PE_consolidated(from 2021-03-31);PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2022-04-29,not found,not found,not found,PE_consolidated(from 2021-03-31);PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2022-05-31,not found,not found,not found,PE_consolidated(from 2021-03-31);PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2022-06-30,not found,not found,not found,PE_consolidated(from 2021-03-31);PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2022-07-29,not found,not found,not found,PE_consolidated(from 2021-03-31);PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2022-08-30,not found,not found,not found,PE_consolidated(from 2021-03-31);PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2022-09-30,not found,not found,not found,PE_consolidated(from 2021-03-31);PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2022-10-31,not found,not found,not found,PE_consolidated(from 2021-03-31);PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2022-11-30,not found,not found,not found,PE_consolidated(from 2021-03-31);PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2022-12-30,21.79,4.25,1.27,PE_consolidated(from 2021-03-31);PB_standalone,REPORTED,https://tapetide.com/insight/market-valuation/nifty-pe-ratio-history
2023-01-31,not found,not found,not found,PE_consolidated(from 2021-03-31);PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2023-02-28,not found,not found,not found,PE_consolidated(from 2021-03-31);PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2023-03-31,not found,not found,not found,PE_consolidated(from 2021-03-31);PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2023-04-28,not found,not found,not found,PE_consolidated(from 2021-03-31);PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2023-05-31,not found,not found,not found,PE_consolidated(from 2021-03-31);PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2023-06-30,not found,not found,not found,PE_consolidated(from 2021-03-31);PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2023-07-31,not found,not found,not found,PE_consolidated(from 2021-03-31);PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2023-08-31,not found,not found,not found,PE_consolidated(from 2021-03-31);PB_standalone,not found,https://www.niftyindices.com/reports/historical-data
2023-09-29,not found,not found,not found,PE_consolidated;PB_consolidated(from 2023-09-29),not found,https://www.niftyindices.com/reports/historical-data
2023-10-31,not found,not found,not found,PE_consolidated;PB_consolidated(from 2023-09-29),not found,https://www.niftyindices.com/reports/historical-data
2023-11-30,not found,not found,not found,PE_consolidated;PB_consolidated(from 2023-09-29),not found,https://www.niftyindices.com/reports/historical-data
2023-12-29,23.17,3.81,1.28,PE_consolidated;PB_consolidated(from 2023-09-29),REPORTED,https://tapetide.com/insight/market-valuation/nifty-pe-ratio-history
2024-01-31,not found,not found,not found,PE_consolidated;PB_consolidated(from 2023-09-29),not found,https://www.niftyindices.com/reports/historical-data
2024-02-29,not found,not found,not found,PE_consolidated;PB_consolidated(from 2023-09-29),not found,https://www.niftyindices.com/reports/historical-data
2024-03-28,not found,not found,not found,PE_consolidated;PB_consolidated(from 2023-09-29),not found,https://www.niftyindices.com/reports/historical-data
2024-04-30,not found,not found,not found,PE_consolidated;PB_consolidated(from 2023-09-29),not found,https://www.niftyindices.com/reports/historical-data
2024-05-31,not found,not found,not found,PE_consolidated;PB_consolidated(from 2023-09-29),not found,https://www.niftyindices.com/reports/historical-data
2024-06-28,not found,not found,not found,PE_consolidated;PB_consolidated(from 2023-09-29),not found,https://www.niftyindices.com/reports/historical-data
2024-07-31,not found,not found,not found,PE_consolidated;PB_consolidated(from 2023-09-29),not found,https://www.niftyindices.com/reports/historical-data
2024-08-30,not found,not found,not found,PE_consolidated;PB_consolidated(from 2023-09-29),not found,https://www.niftyindices.com/reports/historical-data
2024-09-30,not found,not found,not found,PE_consolidated;PB_consolidated(from 2023-09-29),not found,https://www.niftyindices.com/reports/historical-data
2024-10-31,not found,not found,not found,PE_consolidated;PB_consolidated(from 2023-09-29),not found,https://www.niftyindices.com/reports/historical-data
2024-11-29,not found,not found,not found,PE_consolidated;PB_consolidated(from 2023-09-29),not found,https://www.niftyindices.com/reports/historical-data
2024-12-31,21.79,3.53,1.27,PE_consolidated;PB_consolidated(from 2023-09-29),REPORTED,https://tapetide.com/insight/market-valuation/nifty-pe-ratio-history
2025-01-31,not found,not found,not found,PE_consolidated;PB_consolidated(from 2023-09-29),not found,https://www.niftyindices.com/reports/historical-data
2025-02-28,not found,not found,not found,PE_consolidated;PB_consolidated(from 2023-09-29),not found,https://www.niftyindices.com/reports/historical-data
2025-03-28,not found,not found,not found,PE_consolidated;PB_consolidated(from 2023-09-29),not found,https://www.niftyindices.com/reports/historical-data
2025-04-30,not found,not found,not found,PE_consolidated;PB_consolidated(from 2023-09-29),not found,https://www.niftyindices.com/reports/historical-data
2025-05-30,not found,not found,not found,PE_consolidated;PB_consolidated(from 2023-09-29),not found,https://www.niftyindices.com/reports/historical-data
2025-06-30,not found,not found,not found,PE_consolidated;PB_consolidated(from 2023-09-29),not found,https://www.niftyindices.com/reports/historical-data
2025-07-31,not found,not found,not found,PE_consolidated;PB_consolidated(from 2023-09-29),not found,https://www.niftyindices.com/reports/historical-data
2025-08-29,not found,not found,not found,PE_consolidated;PB_consolidated(from 2023-09-29),not found,https://www.niftyindices.com/reports/historical-data
2025-09-30,not found,not found,not found,PE_consolidated;PB_consolidated(from 2023-09-29),not found,https://www.niftyindices.com/reports/historical-data
2025-10-31,not found,not found,not found,PE_consolidated;PB_consolidated(from 2023-09-29),not found,https://www.niftyindices.com/reports/historical-data
2025-11-28,not found,not found,not found,PE_consolidated;PB_consolidated(from 2023-09-29),not found,https://www.niftyindices.com/reports/historical-data
2025-12-31,22.75,3.55,1.28,PE_consolidated;PB_consolidated(from 2023-09-29),REPORTED,https://tapetide.com/insight/market-valuation/nifty-pe-ratio-history
2026-01-30,not found,not found,not found,PE_consolidated;PB_consolidated(from 2023-09-29),not found,https://www.niftyindices.com/reports/historical-data
2026-02-27,not found,not found,not found,PE_consolidated;PB_consolidated(from 2023-09-29),not found,https://www.niftyindices.com/reports/historical-data
2026-03-30,not found,not found,not found,PE_consolidated;PB_consolidated(from 2023-09-29),not found,https://www.niftyindices.com/reports/historical-data
2026-04-30,not found,not found,not found,PE_consolidated;PB_consolidated(from 2023-09-29),not found,https://www.niftyindices.com/reports/historical-data
2026-05-29,not found,not found,not found,PE_consolidated;PB_consolidated(from 2023-09-29),not found,https://www.niftyindices.com/reports/historical-data
2026-06-30,not found,not found,not found,PE_consolidated;PB_consolidated(from 2023-09-29),not found,https://www.niftyindices.com/reports/historical-data
2026-07-31,not found,not found,not found,PE_consolidated;PB_consolidated(from 2023-09-29),not found,https://www.niftyindices.com/reports/historical-data
2026-08-31,not found,not found,not found,PE_consolidated;PB_consolidated(from 2023-09-29),not found,https://www.niftyindices.com/reports/historical-data
2026-09-30,not found,not found,not found,PE_consolidated;PB_consolidated(from 2023-09-29),not found,https://www.niftyindices.com/reports/historical-data
2026-10-30,not found,not found,not found,PE_consolidated;PB_consolidated(from 2023-09-29),not found,https://www.niftyindices.com/reports/historical-data
2026-11-30,not found,not found,not found,PE_consolidated;PB_consolidated(from 2023-09-29);month not closed at time of writing,not found,https://www.niftyindices.com/reports/historical-data
```

## Gaps and where to fill them

1. Nifty P/E, P/B, DY: 311 of 323 months not found. The official series sits behind a POST form at niftyindices.com/reports/historical-data (NIFTY 50, "P/E, P/B & Div Yield") that my workspace cannot reach; download the daily file there (or NSE archive files ind_close_all_DDMMYYYY.csv) and keep the last trading day of each month.
2. Standalone P/E after 2021-03-30 is not published by NSE; a standalone series would have to be rebuilt from constituent filings.
3. Surprise flags are mostly "unknown". Fill FOMC from fed funds futures surprise datasets (Kuttner style; SF Fed Bauer-Swanson series) and RBI from Reuters/Bloomberg poll medians vs outcome.
4. RBI time_ist for most MPC meetings since 2020 not confirmed; news timestamps suggest about 10:00 IST but each RBI pre-policy notice ("resolution will be placed on the website at...") should be checked.
5. RBI 2015-12-01 and 2016-06-07 exact days, and the 2022-11-03 special MPC meeting, are UNSURE; check the RBI press release archive for those months.
6. FOMC calls with no statement are omitted: 2008-01-09, 2008-07-24, 2008-09-29, 2009-01-16, 2009-02-07, 2009-06-03, 2010-10-15, 2011-08-01, 2011-11-28, 2013-10-16, 2014-03-04; the 2020-03-17/18 meeting was cancelled. All listed on the Fed fomchistoricalYYYY pages.
7. FOMC 2026-12-09 and RBI 2026-12-04 decisions are still pending; re-pull after they happen. The Fed revised its 2027 calendar on 2026-11-12 (Oct 2027 meeting will have no policy decision).
8. Budget dates 2011 to 2025 are REPORTED (news archives); indiabudget.gov.in speech PDFs would upgrade them to CONFIRMED, and NSE circulars would confirm the 2015, 2020 and 2025 Saturday sessions.
9. next_india_session is derived from an exchange calendar library, not read from NSE; cross-check against the price file you join to, especially around muhurat days and Saturday special sessions.
10. MPC stance strings were re-read in RBI text for about half the MPC rows (spread across 2016 to 2026); the rest follow RBI's published stance sequence but were not re-opened one by one.
