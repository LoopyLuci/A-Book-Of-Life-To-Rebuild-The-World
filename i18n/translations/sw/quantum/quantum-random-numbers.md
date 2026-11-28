# Uzalishaji wa Namba Nasibu za Kwantamu

> **Domain:** quantum | **Difficulty:** apprentice | **Safety:** green

*Nyenzo ya marejeleo pekee. Thibitisha taarifa hii kwa vyanzo vya msingi na wataalamu waliohitimu kabla ya kuitegemea. Ingizo hili si chanzo pekee cha taarifa.*

## Overview

Programu peke yake ni ya uamuzi (deterministic), kwa hiyo namba nasibu ambazo haziwezi kutabiriwa zinahitaji chanzo cha kimwili cha entropi. Mchakato wa kwantamu unaweza kuwa chanzo kama hicho. Ingizo hili linaeleza jinsi jenereta ya kweli ya namba nasibu inavyojengwa kutoka chanzo cha kimwili, jinsi matokeo yake yanavyorekebishwa na kupimwa, na kwa nini kutotabirika kwa chanzo lazima kuonyeshwe badala ya kudhaniwa. Msomaji ataweza kutaja kila hatua na jaribio lake.

## Prerequisites

- Wazo la msingi kuhusu uwezekano na biti nasibu.
- Tofauti kati ya jenereta ya pseudorandom, ambayo ni ya uamuzi, na jenereta ya kweli ya namba nasibu, inayotumia mchakato wa kimwili.

## Materials & Tools

Hakuna. Ingizo hili linaeleza kanuni na halitoi hatua zozote za ujenzi, uunganishaji wa nyaya, au uendeshaji. Sehemu ambazo jenereta hutumia ni hizi:

- Chanzo cha kimwili cha entropi. Makala ya jenereta za namba nasibu za vifaa inataja aina nne: kelele ya umeme, oscillators zinazojiendesha, kaosi, na athari za kwantamu.
- Kidijitizaji, kinachobadilisha matokeo ya analogi kuwa uwakilishi wa binari.
- Kiboreshaji, ambacho ni kidondoo cha nasibu (randomness extractor).
- Vipimo vya afya, vinavyoendeshwa kwenye mkondo wa biti.
- Jenereta ya pseudorandom iliyo salama kwa kriptografia, iliyopandwa kutoka chanzo.
- Nyaraka za majaribio za NIST: SP 800-90B kwa chanzo cha entropi, na SP 800-22 kwa majaribio ya takwimu.

## Procedure

1. Chagua chanzo cha kimwili cha entropi. Chanzo lazima kiwe mchakato wa kimwili ambao hauwezi kudhibitiwa, kuhesabiwa au kutabiriwa kikamilifu. Athari ya kwantamu ni aina moja ya chanzo. Mchakato wa kelele wa kawaida (classical) ni aina nyingine.
2. Weka kikomo cha chini kwa kiwango cha entropi cha chanzo. Makala kuhusu kidondoo cha nasibu inaeleza kwamba kikomo kama hicho kinaweza kuwekwa kwa chanzo chenye nasibu dhaifu, na kwamba kikomo hicho ndicho kidondoo kinachokitegemea.
3. Dijitizi matokeo. Chanzo kwa kawaida ni cha analogi, kwa hiyo kidijitizaji hukibadilisha kuwa uwakilishi wa binari.
4. Rekebisha biti kwa kidondoo cha nasibu. Kidondoo kinapokea chanzo chenye nasibu dhaifu na mbegu fupi yenye nasibu sawa, na kutoa matokeo yanayoonekana kuwa huru kutoka kwa chanzo na yaliyosambazwa sawasawa. Chanzo daima ni kirefu kuliko matokeo.
5. Endesha vipimo vya afya kwenye mkondo wa biti, kama makala ya jenereta za namba nasibu za vifaa inavyoeleza.
6. Hakiki chanzo cha entropi kwa vipimo vya NIST SP 800-90B, ambavyo vinaweka kanuni za usanifu na vipimo vya uhakiki kwa vyanzo vya entropi.
7. Pima matokeo kwa nasibu ya takwimu kwa kutumia seti ya NIST SP 800-22. Seti hii ni hatua tofauti na uhakiki.
8. Tumia biti za kweli za nasibu kupanda jenereta ya pseudorandom iliyo salama kwa kriptografia. Njia ya kawaida ya kutimiza mahitaji ya usiri wa matumizi ya kriptografia ni kupanda jenereta ya pseudorandom kutoka jenereta ya kweli ya namba nasibu. Jenereta ya vifaa kwa kawaida hutoa biti chache tu za nasibu kwa sekunde.

Vyanzo vilivyosomwa kwa ingizo hili havitoi kiwango cha biti, ukubwa wa sampuli, kizingiti cha vipimo vya afya wala alama ya kupita kwa seti ya takwimu. Kwa hiyo ingizo hili halitoi namba kwa ajili yake. Msomaji apate takwimu hizo kutoka nyaraka za NIST zenyewe, au kwa mtaalamu aliyehitimu.

## Safety Notes

- Matokeo ya entropi ya chini ndiyo hatari kuu. Algoriti za kriptografia zinazotegemea namba nasibu za entropi ya chini zinaweza kuvunjwa kabisa. Matokeo ya jenereta isiyothibitishwa hayapaswi kutumika kwa funguo au nonce.
- Vipimo vya takwimu peke yake havithibitishi chanzo cha entropi. Uhakiki ni hatua tofauti chini ya vipimo vya NIST SP 800-90B. Kagua chanzo dhidi ya kiwango hicho kabla ya kukitegemea.
- Ingizo hili halitoi hatua za vifaa. Usijenge jenereta kutokana nalo.
- Umahiri: jenereta kwa matumizi ya kriptografia inahitaji mafunzo katika kriptografia na takwimu, ambayo ingizo hili halitoi.

## Verification

- **Status:** draft
- **Tested by:** —
- **Date:** —

## Sources

- Hardware random number generator (CC-BY-SA-4.0, en)
- Randomness extractor (CC-BY-SA-4.0, en)
- Random Bit Generation (public-domain, en)
- Zufallszahlengenerator (CC-BY-SA-4.0, de)
