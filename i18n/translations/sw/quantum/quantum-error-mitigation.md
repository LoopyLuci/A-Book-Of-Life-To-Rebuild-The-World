# Upunguzaji wa Makosa ya Kwantamu

> **Domain:** quantum | **Difficulty:** master | **Safety:** green

*Nyenzo ya marejeleo pekee. Thibitisha taarifa hii kwa vyanzo vya msingi na wataalamu waliohitimu kabla ya kuitegemea. Ingizo hili si chanzo pekee cha taarifa.*

## Overview

Upunguzaji wa makosa hupunguza athari ya kelele kwenye matokeo ya saketi ya kwantamu yenye kelele. Huendesha seti ya saketi na kutumia uchakataji wa baadaye kwenye data iliyopimwa. Haisahihishi makosa wakati wa uendeshaji, kama urekebishaji wa makosa ya kwantamu unavyofanya, kwa hiyo unaweza tu kutumia matokeo ya saketi zenye kelele. Msomaji ataweza kutaja mbinu kuu za upunguzaji, kueleza kila moja inadhania nini, na kueleza kila moja inagharimu vipimo vya ziada kiasi gani.

## Prerequisites

- Ingizo kuhusu urekebishaji wa makosa ya kwantamu, au ujuzi wa vitendo juu yake.
- Wazo la vitendo kuhusu thamani inayotarajiwa (expectation value) na algoriti ya kutofautiana (variational algorithm), kama variational quantum eigensolver.
- Mafunzo katika kompyuta ya kwantamu na takwimu kwa data iliyosampuliwa. Ingizo hili halitoi mafunzo hayo.

## Materials & Tools

Hakuna. Ingizo hili linaeleza mbinu na halitoi hatua zozote za programu, vifaa au uendeshaji. Sehemu ambazo mbinu hutumia ni hizi:

- Kichakataji cha kwantamu chenye kelele, aina ambayo makala ya NISQ inaiita kifaa cha NISQ.
- Kichakataji cha kawaida (classical), kwa uchakataji wa baadaye na kwa kiboreshaji (optimiser).
- Seti ya saketi, inayoendeshwa badala ya saketi moja.

## Procedure

1. Chagua saketi ambayo matokeo yake ni thamani inayotarajiwa. Katika algoriti ya kutofautiana, kichakataji cha kwantamu hukokotoa thamani inayotarajiwa ya mfumo kuhusiana na observable, mara nyingi Hamiltonian, na kiboreshaji cha kawaida huboresha makisio.
2. Endesha seti ya saketi, si moja tu. Mbinu hupunguza athari ya kelele kwa kuendesha seti hiyo na kuchakata baadaye data iliyopimwa.
3. Chagua mbinu. Makala ya NISQ inataja tatu: extrapolation ya kelele-sifuri, uthibitishaji wa ulinganifu (symmetry verification), na kuondoa makosa kwa uwezekano (probabilistic error cancellation).
4. Kwa extrapolation ya kelele-sifuri, ongeza kelele ya saketi kwa makusudi kisha extrapolate matokeo hadi kikomo cha kelele-sifuri. Mbinu hii inadhania makosa hukua kwa utabirikaji kulingana na kiwango cha kelele. Panga polynomial au kazi ya kielelezo kwenye data yenye kelele ili kukisia matokeo yasiyo na kelele.
5. Kwa uthibitishaji wa ulinganifu, linganisha kila matokeo yaliyopimwa na sheria ya uhifadhi ya mfumo, kama idadi ya chembe au spin katika tatizo la kemia. Tupa matokeo yanayokiuka ulinganifu, au urekebishe kwa post-selection.
6. Kwa kuondoa makosa kwa uwezekano, andika shughuli bora kama michanganyiko ya mstari ya shughuli zenye kelele zinazoweza kuendeshwa kwenye vifaa. Gharama ya ziada ya sampuli kwa kawaida hukua kwa kielelezo kulingana na kiwango cha makosa.
7. Panga gharama. Upunguzaji unahitaji vipimo zaidi kuliko saketi isiyopunguzwa. Tofauti ya extrapolation ya kelele-sifuri inayosaidiwa na usafi (purity-assisted) hufikia viwango vya juu vya makosa, ambapo extrapolation ya kawaida inashindwa, kwa gharama ya vipimo vya ziada.

Vyanzo vilivyosomwa kwa ingizo hili havitoi namba ya gharama ya ziada ya mbinu yoyote, kwa hiyo hakuna namba iliyotolewa hapa. Msomaji apate namba hiyo kutoka chanzo cha msingi.

## Safety Notes

- Hakuna hatari ya kimwili iliyoelezwa katika ingizo hili. Hatari ni matokeo yasiyo sahihi. Thamani iliyopunguzwa inaweza kuonekana sahihi zaidi kuliko ilivyo, na kila mbinu inashikilia tu ndani ya dhana zake.
- Kuondoa makosa kwa uwezekano kunafaa tu kwa saketi zenye kelele ya chini kiasi, kwa sababu gharama yake ya sampuli hukua kwa kielelezo kulingana na kiwango cha makosa.
- Uchaguzi wa mbinu unapaswa kulingana na tatizo na vifaa. Hakiki matokeo dhidi ya chanzo cha msingi kabla ya kuyategemea.

## Verification

- **Status:** draft
- **Tested by:** —
- **Date:** —

## Sources

- Noisy intermediate-scale quantum computing (CC-BY-SA-4.0, en)
- Quantum error correction (CC-BY-SA-4.0, en)
- Quantenfehlerkorrektur (CC-BY-SA-4.0, de)
- Variational quantum eigensolver (CC-BY-SA-4.0, en)
