# Misingi ya Usambazaji wa Funguo za Kwantamu

> **Domain:** quantum | **Difficulty:** journeyman | **Safety:** green

*Nyenzo ya marejeleo pekee. Thibitisha taarifa hii kwa vyanzo vya msingi na wataalamu waliohitimu kabla ya kuitegemea. Ingizo hili si chanzo pekee cha taarifa.*

## Overview

Usambazaji wa funguo za kwantamu (QKD) unawaruhusu pande mbili kutengeneza ufunguo wa siri wa nasibu unaoshirikiwa. Pia unawaruhusu kugundua mtu wa tatu aliyepima ufunguo huo, na unatupa ufunguo pindi hilo linapotokea. QKD hutengeneza ufunguo pekee. Haibebi data ya ujumbe. Msomaji ataweza kupitia hatua za BB84, kueleza ukaguzi wa makosa unaofichua msikilizaji wa siri, na kutaja masharti ufunguo lazima utimize kabla ya kutumika.

## Prerequisites

- Wazo la msingi kuhusu usimbaji wa ulinganifu (symmetric encryption) na one-time pad.
- Wazo la msingi kuhusu upolarisheni wa fotoni kama mfumo wa kwantamu wenye hali mbili.
- Chaneli ya kawaida (classical) iliyothibitishwa kati ya pande mbili. QKD kwa kawaida hutegemea moja, na ingizo kuhusu usanidi wake halijashughulikiwa hapa.

## Materials & Tools

Hakuna. Ingizo hili linaeleza itifaki na halitoi hatua zozote za ujenzi, uunganishaji wa nyaya, au uendeshaji. Sehemu ambazo mfumo wa QKD hutumia ni hizi:

- Fotoni moja, kila moja ikibeba biti moja kama hali ya upolarisheni ya orthogonal.
- Kebo ya nyuzi-optiki kama chaneli ya kwantamu.
- Rotata za Faraday, zinazoweka msingi wa kipimo kwa kuzungusha upolarisheni kwa digrii 0 au 45.
- Kigawanyaji cha boriti chenye upolarisheni na vigunduzi vya fotoni moja upande wa mpokeaji.
- Chaneli ya kawaida ya umma, ambayo lazima ithibitishwe.
- Algoriti ya usimbaji wa ulinganifu, kama Advanced Encryption Standard, inayotumia ufunguo kusimba ujumbe.

## Procedure

1. Tuma fotoni moja moja. Mtumaji anasimba kila biti kama hali ya upolarisheni katika moja ya misingi miwili, na kutuma fotoni kupitia chaneli ya kwantamu.
2. Pima katika msingi wa nasibu. Mpokeaji anachagua msingi kwa nasibu kwa kila fotoni. Kigawanyaji cha boriti chenye upolarisheni na vigunduzi vya fotoni moja vinasoma matokeo.
3. Linganisha misingi. Pande mbili zinatangaza misingi yao kupitia chaneli ya umma. Zinabakiza biti tu ambazo pande zote zilitumia msingi uleule.
4. Kagua uwepo wa msikilizaji wa siri. Mtumaji anachagua kwa nasibu nusu ya biti zinazolingana na kuzifichua, ili kiwango cha makosa kikadiriwe. Msikilizaji anayepima ufunguo lazima aingize makosa yanayoweza kugunduliwa.
5. Linganisha kiwango cha makosa na kizingiti. Kama kiwango cha usikilizaji wa siri kiko chini ya kizingiti, pande zinaweza kutengeneza ufunguo ambao umehakikishwa kuwa salama. Kikizidi kizingiti, hakuna ufunguo salama unaowezekana.
6. Tupa ufunguo unaozidi kizingiti. Ufunguo unatupwa na utengenezaji na usafirishaji wa ufunguo unaanza upya. Mawasiliano yanasitishwa pale ambapo hakuna ufunguo salama unaowezekana.
7. Patanisha na ongeza usalama. Chini ya kizingiti, pande zinatumia upatanishaji wa taarifa (information reconciliation) na ukuzaji wa faragha (privacy amplification) ili kuunda ufunguo wa siri unaoshirikiwa.
8. Tumia ufunguo kwa kisimbo salama pekee. QKD hutengeneza ufunguo. Kisha ujumbe husimbwa kwa algoriti ya ulinganifu, au kwa one-time pad ambayo ufunguo wake ni wa nasibu, angalau urefu wa ujumbe, na haitumiwi tena kamwe.

Vyanzo vilivyosomwa kwa ingizo hili havitoi kizingiti cha makosa, urefu wa ufunguo wala umbali. Kwa hiyo ingizo hili halitoi namba kwa ajili yake. Msomaji apate takwimu hizo kutoka chanzo cha msingi au kwa mtaalamu aliyehitimu.

## Safety Notes

- Kutumia tena ufunguo: ufunguo wa one-time pad hauna budi kamwe kutumika tena, kwa jumla au kwa sehemu. Kutumia tena kunaharibu usalama wa mfumo.
- Nasibu: ufunguo wa one-time pad lazima uwe wa nasibu kweli. Ufunguo usio wa nasibu si salama kwa matumizi haya.
- Uthibitishaji: QKD kwa kawaida hutegemea chaneli ya kawaida iliyothibitishwa. Chaneli hiyo inahitaji ufunguo wa ulinganifu au funguo za umma zilizowekwa tayari.
- Kizingiti: kama kiwango cha makosa kiko juu ya kizingiti, tupa ufunguo. Usitumie ufunguo ambao ukaguzi umeukataa.
- Ingizo hili halitoi hatua za vifaa. Usijenge mfumo wa QKD kutokana nalo.
- Umahiri: utumiaji wa QKD unahitaji mafunzo katika usimbaji fiche na fizikia ya chaneli, ambayo ingizo hili halitoi.

## Verification

- **Status:** draft
- **Tested by:** —
- **Date:** —

## Sources

- Quantum key distribution (CC-BY-SA-4.0, en)
- BB84 (CC-BY-SA-4.0, en)
- One-time pad (CC-BY-SA-4.0, en)
- Quantenschlüsselaustausch (CC-BY-SA-4.0, de)
