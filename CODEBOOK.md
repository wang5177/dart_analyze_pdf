# Data Codebook: extracted_data_final.csv

## Column Dictionary

| Column (Korean) | Column (English) | Type | Description |
|---|---|---|---|
| `key` | key | string | Unique identifier: `{stock_code}_{year}_{quarter}` |
| `corp_name` | company_name | string | Korean company name (기업명) |
| `stock_code` | stock_code | string (6-digit) | KRX ticker code (종목코드) |
| `year` | year | integer | Fiscal year (회계연도), 2015–2024 |
| `quarter` | quarter | string | Q1 / Q2 / Q3 / Q4 |
| `rcept_no` | dart_accession_no | string | DART filing accession number (접수번호) |
| `status` | status | string | Extraction status: `ok` / `no_chunk` / `empty_chunk` |
| `매출액` | revenue | float (KRW) | Net sales / Operating revenue |
| `영업이익` | operating_income | float (KRW) | Operating profit (loss) |
| `당기순이익` | net_income | float (KRW) | Net income (loss) attributable to owners |
| `판매비와관리비` | sga_expense | float (KRW) | Selling, general & administrative expenses |
| `연구개발비` | rd_expense | float (KRW) | Research & development expenditure |
| `광고선전비` | ad_expense | float (KRW) | Advertising & promotional expense |

**Unit**: All monetary values are in **Korean Won (KRW)**, single-unit (원).  
**Accounting basis**: Consolidated financial statements (연결재무제표) preferred; standalone (별도) used if consolidated unavailable.  
**Period**: 3-month quarter figures (Q2/Q3 are 3-month values, not cumulative).

---

## Quarter Code Mapping

| quarter | DART report type | Period end month |
|---|---|---|
| Q1 | 1분기보고서 (11013) | March |
| Q2 | 반기보고서 (11012) | June |
| Q3 | 3분기보고서 (11014) | September |
| Q4 | 사업보고서 (11011) | December |

---

## Company List (148 firms, stock_code → corp_name)

| stock_code | corp_name | Sector |
|---|---|---|
| 005930 | 삼성전자 | Semiconductor / Electronics |
| 000660 | SK하이닉스 | Semiconductor |
| 006400 | 삼성SDI | Battery / Electronics |
| 009150 | 삼성전기 | Electronics |
| 066570 | LG전자 | Electronics |
| 011070 | LG이노텍 | Electronics |
| 034220 | LG디스플레이 | Display |
| 042700 | 한미반도체 | Semiconductor equipment |
| 007660 | 이수페타시스 | PCB |
| 373220 | LG에너지솔루션 | Battery |
| 005380 | 현대자동차 | Automobile |
| 000270 | 기아 | Automobile |
| 012330 | 현대모비스 | Auto parts |
| 064350 | 현대로템 | Railway / Defense |
| 011210 | 현대위아 | Auto parts |
| 018880 | 한온시스템 | Auto thermal mgmt |
| 204320 | HL만도 | Auto parts |
| 007340 | 지엠비코리아 | Auto parts |
| 161390 | 한국타이어앤테크놀로지 | Tire |
| 073240 | 금호타이어 | Tire |
| 005850 | 에스엘 | Auto lighting |
| 012450 | 한화에어로스페이스 | Defense / Aerospace |
| 034020 | 두산에너빌리티 | Heavy industry / Power |
| 329180 | HD현대중공업 | Shipbuilding |
| 009540 | HD한국조선해양 | Shipbuilding |
| 010140 | 삼성중공업 | Shipbuilding |
| 298040 | 효성중공업 | Heavy industry |
| 010120 | LS ELECTRIC | Electric equipment |
| 272210 | 한화시스템 | Defense / IT |
| 079550 | LIG넥스원 | Defense |
| 047810 | 한국항공우주 | Aerospace / Defense |
| 267260 | 현대일렉트릭앤에너지시스템 | Electric equipment |
| 443060 | HD현대마린솔루션 | Marine service |
| 071970 | STX엔진 | Engine |
| 207940 | 삼성바이오로직스 | Bio / Pharma |
| 068270 | 셀트리온 | Bio / Pharma |
| 326030 | 에스케이바이오팜 | Pharma |
| 000100 | 유한양행 | Pharma |
| 128940 | 한미약품 | Pharma |
| 302440 | SK바이오사이언스 | Vaccine / Bio |
| 009420 | 한올바이오파마 | Pharma |
| 069620 | 대웅제약 | Pharma |
| 161890 | 한국콜마 | Cosmetics / Contract mfg |
| 008930 | 한미사이언스 | Pharma holding |
| 006280 | 녹십자 | Pharma / Blood products |
| 185750 | 종근당 | Pharma |
| 137310 | 에스디바이오센서 | Diagnostics |
| 010130 | 고려아연 | Non-ferrous metals |
| 005490 | POSCO홀딩스 | Steel |
| 003670 | 포스코퓨처엠 | Battery materials |
| 051910 | LG화학 | Chemical / Battery |
| 096770 | SK이노베이션 | Energy / Chemical |
| 009830 | 한화솔루션 | Chemical / Solar |
| 066970 | 엘앤에프 | Battery cathode |
| 011780 | 금호석유 | Petrochemical |
| 011170 | 롯데케미칼 | Chemical |
| 011790 | SKC | Chemical / Film |
| 004000 | 롯데정밀화학 | Specialty chemical |
| 014680 | 한화 | Defense / Chemical conglomerate |
| 017960 | 한국카본 | Carbon fiber |
| 004020 | 현대제철 | Steel |
| 002380 | 케이씨씨 | Paint / Silicone |
| 103140 | 풍산 | Copper / Defense |
| 093370 | 후성 | Specialty gas / Chemical |
| 006650 | 대한유화 | Petrochemical |
| 285130 | SK케미칼 | Chemical / Bio |
| 008730 | 율촌화학 | Packaging film |
| 005420 | 코스모화학 | Titanium / Chemical |
| 457190 | 에코프로머티리얼즈 | Battery precursor |
| 450080 | 포스코DX | IT / Smart factory |
| 022100 | 포스코인터내셔널 | Trading / Energy |
| 062040 | 에스바이오메딕스 | Cell therapy |
| 004490 | 세방전지 | Battery |
| 001440 | 국제약품 | Pharma |
| 003240 | 태광산업 | Chemical fiber |
| 298050 | HS효성첨단소재 | Carbon fiber / Aramid |
| 112610 | 씨에스윈드 | Wind tower |
| 035420 | NAVER | Internet / Platform |
| 035720 | 카카오 | Internet / Platform |
| 259960 | 크래프톤 | Game |
| 036570 | 엔씨소프트 | Game |
| 251270 | 넷마블 | Game |
| 192080 | 더블유게임즈 | Game |
| 018260 | 삼성에스디에스 | IT service |
| 307950 | 현대오토에버 | IT service / Auto |
| 064400 | 에스엠 | Entertainment |
| 030000 | 제일기획 | Advertising |
| 017670 | SK텔레콤 | Telecom |
| 030200 | KT | Telecom |
| 032640 | LG유플러스 | Telecom |
| 028260 | 삼성물산 | Construction / Trading |
| 000720 | 현대건설 | Construction |
| 047040 | 대우건설 | Construction |
| 375500 | DL이앤씨 | Construction |
| 006360 | GS건설 | Construction |
| 086280 | 현대글로비스 | Logistics |
| 011200 | HMM | Shipping |
| 028670 | 팬오션 | Shipping (dry bulk) |
| 003490 | 대한항공 | Airline |
| 000120 | CJ대한통운 | Logistics |
| 139480 | 이마트 | Retail / Discount store |
| 023530 | 롯데쇼핑 | Retail / Department store |
| 004170 | 신세계 | Retail / Department store |
| 069960 | 현대백화점 | Retail / Department store |
| 282330 | BGF리테일 | Convenience store |
| 007070 | GS리테일 | Retail / Convenience |
| 008770 | 호텔신라 | Hotel / Duty-free |
| 034230 | 파라다이스 | Casino / Hotel |
| 010950 | S-Oil | Refinery / Petrochemical |
| 052690 | 한국전력기술 | Power plant engineering |
| 051600 | 한국전력 | Utility (electricity) |
| 047050 | 포스코인터내셔널 (구 포항 에너지) | Energy |
| 003230 | 삼양식품 | Food |
| 090430 | 아모레퍼시픽 | Cosmetics |
| 278470 | 케이씨씨글라스 | Glass |
| 192820 | 코스맥스 | Cosmetics OEM |
| 004370 | 농심 | Food |
| 007310 | 오뚜기 | Food |
| 003090 | 대웅 | Pharma holding |
| 000080 | 하이트진로 | Beverage / Spirits |
| 005300 | 롯데칠성음료 | Beverage |
| 280360 | 롯데웰푸드 | Food |
| 026960 | 동서 | Coffee / Food |
| 033780 | KT&G | Tobacco |
| 097950 | CJ제일제당 | Food / Bio |
| 271560 | 오리온 | Confectionery |
| 006040 | 동원산업 | Fishery / Tuna |
| 014820 | 동원시스템즈 | Packaging |
| 001680 | 대상 | Food / Chemical |
| 002840 | 이화공영 | Construction |
| 268280 | 에이치엘비 | Bio / Shipping |
| 352820 | 하이브 | Entertainment / K-pop |
| 111770 | 영원무역 | Apparel / Outdoor |
| 017800 | 현대엘리베이터 | Elevator |
| 012750 | 에스원 | Security service |
| 021240 | 코웨이 | Home appliance rental |
| 009240 | 한샘 | Furniture / Interior |
| 383220 | F&F | Fashion / Apparel |
| 120110 | 코스모신소재 | Battery materials |
| 069260 | 휴비스 | Chemical fiber |
| 001450 | 현대해상화재보험 | Insurance |
| 002030 | 아세아시멘트 | Cement |
| 000150 | 두산 | Conglomerate |
| 241560 | 두산밥캣 | Construction equipment |
| 454910 | 에코프로비엠 | Battery cathode |
| 051900 | LG생활건강 | Cosmetics / HPC |

---

## Missing Value (null) Guide

| Situation | Meaning |
|---|---|
| `연구개발비` = null (all quarters) | Company has no R&D activity (shipping, advertising agencies, casinos) |
| `광고선전비` = null (all quarters) | B2B company with no advertising spend (shipbuilding, steel) |
| `매출액` = null | DART filing not found, or non-standard XML format |
| Any field null after 2021 Q4 for `373220` | LG에너지솔루션 spun off from LG Chem; prior-year comparison not meaningful |

---

## Correction Transparency

All value corrections are documented in codebooks stored at:  
`Research_Data/codebooks/`

| File | Records | Method |
|---|---|---|
| `unit_fix.csv` | 111 | Manual: XML confirmed unit error |
| `direct_fix.csv` | 83 | Manual: XML confirmed correct value |
| `auto_unit_fix.csv` | 415 | Automatic: million-won unit mismatch detection |
| `auto_unit_fix2.csv` | 123 | Automatic: thousand-won unit mismatch detection |

---

*Last updated: 2026-04-09*
