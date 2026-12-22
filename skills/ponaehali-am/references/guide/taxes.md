# Taxes and declarations

Reading notes of 2026-12-22 on the pages of this section. They point to pages, they do not replace them: check the page before you quote it, and trust the page where the two differ. `X#anchor` is page `X`, section `{#anchor}`; capital-letter names are page aliases, given in full on the first lines. "Gaps" lists what this section lacks: search the whole base before saying there is no answer.

## Slug aliases
DECL=podacha-deklaratsii-fl-i-oplata-ndfl-v-armenii
SCEN=nalogooblozhenie-dlya-immigrantov-v-ra-chastye-stsenarii-raboty-i-ih-nalogovaya-nagruzka
BASICS=osnovy-nalogooblozhenie-dlya-immigrantov-v-armenii
EMP=nalogovaya-nagruzka-v-ra-pri-rabote-v-nayme-2025
ETSP=etsp-ot-ekeng-poluchenie-ustanovka-arx-cosign-i-tsifrovaya-podpis-nalogovyh-dokumentov
MID=ispolzovanie-mobile-id-kak-etsp-dlya-podpisi-dokumentov
DOCS=poluchenie-nalogovyh-dokumentov-vypisok-spravok-v-nalogovoy-armenii
INC=poluchenie-spravki-o-dohodah-i-nalogah-fl-v-armenii
TIN=poluchenie-nomera-nalogoplatelshchika-tin-hvhh
TINK=kak-uznat-svoy-nomer-nalogoplatelshchika-tin-inn-unn-i-vat
CODES=kody-nalogovyh-organov-razlichnyh-regionov-armenii
CRS=obmen-nalogovoy-informatsiey-v-ramkah-oecd-crs-common-reporting-standard
AUTO=avtoobmen-finansovoy-informatsiey-i-otslezhivanie-poteri-nalogovogo-rezidentstva-rf
FNS=uvedomlenie-fns-rf-ob-otkrytii-scheta-za-rubezhom
FNSREQ=pro-trebovanie-fns-predostavit-dannye-o-dvizhenii-sredstv-po-zarubezhnym-schetam
REFUND=vozvrat-pereplaty-ndfl-v-armenii

## 1. Contradictions
- Declaration deadline, DECL: for 2025 income "со 2 марта по 1 ноября 2026"; standard "со 2 марта по 1 июля". "2027 и последующих годах... (2025 и последующие)... 1 июля": "2025" clashes with the 2026 bullet; the example (2026 income → 2 Mar–1 Jul 2027) is coherent. Before 2025: 20 April; 2025 (for 2024): 1 Nov.
- Гербовый сбор deadline: EMP "до 1 мая следующего года" for self-payers. DECL: not accrued to people without a resident card, pay "по вашему личному желанию"; no date. DECL is newer (experience 2022–2026), EMP is labelled 2025.
- Who owes it: EMP "в теории — у имеющих форму ВНЖ, на практике — всех" and "не уплачивают... нет формы ВНЖ" (but employers withhold it from employees); DECL: not accrued to ФЛ and ИП without "карты резидента" (newer, as above).
- RF tax offset: nalogooblozhenie-dlya-immigrantov-v-ra-chastye-stsenarii-raboty-i-ih-nalogovaya-nagruzka#про-зачёт-ндфл-удержанного-в-рф-в-армении "15% ... Доплата 5%"; SCEN scenarios 1–3 and BASICS "13-15% ... 5-7%". BASICS dates its practice remark "июль 2024", SCEN "сезонов 2023-2025" (later).
- Signature: ETSP calls CoSign "единственной ЭЦП" for tax documents; MID and DECL say mID signs too (newer). REFUND, EMP mention only ЭЦП.
- Statement fee: DOCS "КГД не взымает пошлину за налоговые справки и выписки"; INC: free once a year, repeat "AMD 1K" (+AMD 100 at EasyPay). INC is more specific.
- Proxy notarization, inside DOCS: "Нотариальное заверять доверенность не требуется" vs "придётся оплатить доверенность у нотариуса" (once, up to 3 years). Unresolved; flag both.
- Единый счёт, DECL: НДФЛ sits "вне системы приоритетов... имеет высший приоритет" vs later: early-paid НДФЛ gets "наивысший свободный приоритет", i.e. joins the queue (dated "С 2025").
- Same TIN: TIN and TINK say ИП and ФЛ TIN are identical; DECL footnote: they differ "крайне редко" (the narrow exception).
- CRS payload: AUTO lists name/passport, account numbers and currencies, total receipts; CRS adds DOB, birthplace, address, TIN, 31 Dec aggregated balance, income. CRS is newer and detailed.
- CRS timing: CRS "До 30 сентября года, следующего за отчётным" (Armenia, 2027 for 2026) vs later: no set date (generic). The former cites decree 1522-Ն.

## 2. Traps
- Has an ИП and is about to create ЛК ФЛ: ИП reports may break and regime may reset to "НДС + налог на прибыль" (podacha-deklaratsii-fl-i-oplata-ndfl-v-armenii#важное-предупреждение). Some offices may refuse until ИП is closed (podacha-deklaratsii-fl-i-oplata-ndfl-v-armenii#получение-доступа-к-личному-кабинету-налоговой-для-фл).
- "С 2025 everyone must declare" means adult RA citizens only. Foreigners who are tax residents declare only when some income had no tax agent; employer salary and Armenian bank interest are covered (nalogooblozhenie-dlya-immigrantov-v-ra-chastye-stsenarii-raboty-i-ih-nalogovaya-nagruzka#сценарий-7-работа-в-найме-в-армении, DECL). ИП income in Armenia never goes into the ФЛ declaration.
- Residency: 183+ days, ЦЖИ secondary (BASICS). Certificate usually only in the second half-year; first half only via ЦЖИ (DOCS).
- FX: CBA rate of the day BEFORE receipt (podacha-deklaratsii-fl-i-oplata-ndfl-v-armenii#курсы-обмена-валют-при-расчёте-налоговой-базы).
- Login: without mID choose the non-citizen option; with mID choose the CITIZEN option regardless of citizenship. Since mid-2026 most mID holders lost password login; having both can break submission (podacha-deklaratsii-fl-i-oplata-ndfl-v-armenii#отправка-в-налоговую).
- Form: non-citizens pick "Декларантом не являюсь". CoSign type is "CoSign", not "Cosign Non Residents". Switching ЛК ИП signature to mID disables CoSign for new documents (MID). First two: DECL.
- mID only for resident card / РВП holders (DECL).
- Payment: transfer must carry TIN in its own field, not the comment, or it bounces. e-payments.am per DECL needs SSN (not TIN) and a regional code; code 99 is unavailable there although CODES allows 99 for НДФЛ. Гербовый сбор and medical insurance go to other accounts; гербовый is visible only in ЛК ЮЛ.
- ETSP: certificate PDF must contain your SSN; bank may reject account 1570004596000500, drop the last 0 (etsp-ot-ekeng-poluchenie-ustanovka-arx-cosign-i-tsifrovaya-podpis-nalogovyh-dokumentov#оплата-эцп-банковским-переводом).
- Every rate in EMP is labelled 2025 (НДФЛ 20%; social 5% to AMD 500K, 10%−25K to ~1.125M, then 87.5K). Social, stamp and medical fees for 2026 are on sotsialnye-vznosy-i-sbory-vznos-za-meditsinskoe-strahovanie-v-armenii; its table omits medical insurance.
- SCEN examples are deliberately 2022–2023; scenario 5 (workplace outside RF) is dead since 1 Jan 2025. Its ИП figures (5%, AMD 115M, 20 days) should be checked on the ИП pages.
- AUTO speaks of 2022/2023; FNS says it is not being fully updated (2022 screens); REFUND screenshots are 2024. site_updated 2026 does not mean fresh content.
- DOCS file ends at step 4 of the ИП/ООО certificate: steps missing.
- RF account notification: 30 days, only for RF tax residents; non-residents exempt (FNS, FNSREQ).

## 3. Vocabulary (user → page words)
- налоговая = КГД, ՊԵԿ, SRC (src.am), taxservice.am, petekamutner
- ИНН/УНН/tax ID = TIN, ՀՎՀՀ; НДС ID = TIN/1 ("VAT ID")
- соцкарта = SSN, НЗОУ, ՀԾՀ, "соц номер", "номерной знак общественных услуг"
- подоходный = НДФЛ; армейский/военный сбор = гербовый сбор; соцсбор = социальный взнос
- ЭЦП, CoSign, ARX, OmniSign, Ekeng/ЭКЕНГ/ԵԿԵՆԳ; open-source Mac client = Revenant
- mID, Mobile ID, Есэм/Есем/եսեմ/Yes Em; "Նայնականացման քարտ" = ID-card signature type
- личный кабинет физлица = ЛК ФЛ = self-portal = "новый"; ЛК ИП/ЮЛ = "старый"
- налог с оборота = УСН = упрощённый режим
- "единый счет", "единый налоговый счет", Միասնական հաշվ (account 900008000490)
- СИДН = двойное налогообложение; НР = налоговый резидент(ство); ЦЖИ (also typed ЦНЖ)
- 2-НДФЛ = "выписка/справка о доходах и уплаченных налогах", հաշվի քաղվածք
- CRS = автообмен; self-certification = банковская анкета о резидентстве
- amounts: "AMD 10K"

## 4. Hidden answers
- Do I need to file as a foreigner employed in Armenia? -> nalogooblozhenie-dlya-immigrantov-v-ra-chastye-stsenarii-raboty-i-ih-nalogovaya-nagruzka#сценарий-7-работа-в-найме-в-армении, podacha-deklaratsii-fl-i-oplata-ndfl-v-armenii#кому-необходимо-подавать-декларацию-о-доходах-фл-и-уплачивать-подоходный-налог
- Card payment fee (0.15%, max AMD 500) -> podacha-deklaratsii-fl-i-oplata-ndfl-v-armenii#оплата-из-личного-кабинета-фл
- Which bank app can pay with a TIN -> podacha-deklaratsii-fl-i-oplata-ndfl-v-armenii#banks-specific
- Can my accountant file for me? -> podacha-deklaratsii-fl-i-oplata-ndfl-v-armenii#можно-ли-подать-декларацию-фл-с-помощью-бухгалтера-по-доверенности (banned since spring 2024; 2026 "уполномоченное лицо" untested)
- Residency certificate how-to -> poluchenie-nalogovyh-dokumentov-vypisok-spravok-v-nalogovoy-armenii#справка-подтверждающая-налоговое-резидентство-физического-лица-в-армении
- Must I tell RF employer/broker/bank? -> avtoobmen-finansovoy-informatsiey-i-otslezhivanie-poteri-nalogovogo-rezidentstva-rf#налоговое-резидентство-и-налоговые-агенты
- RF ИП income for RA resident (unsettled, КГД replies attached) -> nalogooblozhenie-dlya-immigrantov-v-ra-chastye-stsenarii-raboty-i-ih-nalogovaya-nagruzka#про-доходы-налоговых-резидентов-ра-от-работы-в-качестве-ип-в-рф
- RF company hiring an RA ИП (импортный НДС) -> nalogooblozhenie-dlya-immigrantov-v-ra-chastye-stsenarii-raboty-i-ih-nalogovaya-nagruzka#сценарий-6-работа-на-компанию-в-рф-в-качестве-ип-в-ра
- RF penalties for unpaid tax -> nalogooblozhenie-dlya-immigrantov-v-ra-chastye-stsenarii-raboty-i-ih-nalogovaya-nagruzka#ответственность-за-неуплату-налогов-в-рф
- RF fines for late account notice -> uvedomlenie-fns-rf-ob-otkrytii-scheta-za-rubezhom#что-будет-если-не-подать-уведомление
- When does nalog.ru signature expire (15 months) -> uvedomlenie-fns-rf-ob-otkrytii-scheta-za-rubezhom#устаревшая-цифровая-подпись
- Bank asks for CRS forms (ACBA, Ardshin, Ameria) -> obmen-nalogovoy-informatsiey-v-ramkah-oecd-crs-common-reporting-standard#форма-для-обновления-клиентских-данных-self-certification-от-acba
- Signing e-request.am appeals, any PDF -> ispolzovanie-mobile-id-kak-etsp-dlya-podpisi-dokumentov#обращения-в-госучреждения-армении, ispolzovanie-mobile-id-kak-etsp-dlya-podpisi-dokumentov#прочие-документы
- TIN at Hrazdan/Tsaghkadzor (Armenian form, notarized passport translation) -> poluchenie-nomera-nalogoplatelshchika-tin-hvhh#если-вы-живёте-в-раздане-или-цахкадзоре
- Income tax refund for tech-sector employees -> nalogovaya-nagruzka-v-ra-pri-rabote-v-nayme-2025#возврат-ндфл-для-ооо-в-технологическом-секторе

## 5. Gaps (not answered in these 16 files)
- Armenian penalties/peni for late filing or payment (BASICS gives only generic "20%, 40%").
- Where in the form to enter foreign tax paid, and what proof КГД wants.
- Account for the social contribution (cell empty in DECL table; prose implies the Единый счёт) and for medical insurance.
- (Social contribution, гербовый сбор and medical insurance for 2026 ARE covered, on sotsialnye-vznosy-i-sbory-vznos-za-meditsinskoe-strahovanie-v-armenii.)
- Whether filing is needed with zero income; any foreigner obligation after 2025.
- Declaration rules for crypto, property sale, dividends/brokerage detail in Armenia.
- Proving RF non-residency without passport stamps (internal passport) in the FNSREQ reply.
- Whether Armenia→RF exchange actually happens.
- Validity period of the INC statement.
