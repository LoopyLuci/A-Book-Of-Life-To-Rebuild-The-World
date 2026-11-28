# Kuantum Kontrol Elektroniği

> **Domain:** quantum | **Difficulty:** journeyman | **Safety:** green

*Yalnızca başvuru materyalidir. Harekete geçmeden önce bu bilgileri birincil kaynaklar ve yetkin uzmanlarla doğrulayın. Bu madde tek bilgi kaynağı değildir.*

## Overview

Süperiletken kübitler şekillendirilmiş mikrodalga darbeleriyle sürülür ve bu darbeleri kontrol elektroniği üretir. Bu madde okuyucunun dijital bir komuttan kübit frekansındaki bir darbeye kadar sinyal yolunu izlemesine ve her donanım parçasının hangi aşamaya ait olduğunu adlandırmasına olanak tanır. NIST, 2023'te kübit tutarlılığıyla sınırlı, tek kübitli kapı sadakatinin (fidelity) %99.5'in üzerinde olduğunu bildirdi; kontrol darbeleri süperiletken dijital devrelerden geliyordu.

## Prerequisites

- Sinüs dalgası, genliği ve fazı hakkında temel bir fikir.
- Kübiti iki seviyeli bir kuantum sistemi olarak görme fikri.

## Materials & Tools

Yok. Bu madde ilkeleri açıklar ve yapım, kablolama ya da işletim adımları vermez. Prosedürde anılan cihazlar, keyfi dalga biçimi üreteci (AWG) ile taşıyıcı frekansı sağlayan bir mikrodalga kaynağıdır.

## Procedure

1. Dijital bir komutla başlayın. Ana işlemci, kontrol ve ölçüm katmanına bir dijital sinyal ya da bit dizisi gönderir.
2. Dijital sinyali bir kontrol dalga biçimine dönüştürün. Kontrol ve ölçüm katmanı dijital sinyalleri analog ya da dalga biçimli kontrol sinyallerine çevirir.
3. Dalga biçiminin zarfını oluşturun. Bir AWG, dalga biçimini belirli zamanlardaki gerilim hedefleri olan noktalar olarak tanımlar. Noktalar arasında atlar ya da ara değerleri hesaplar.
4. Taşıyıcıyı ekleyin. Bir AWG'nin en yüksek frekansı genellikle birkaç gigahertz düzeyindedir; süperiletken kübitler ise mikrodalga frekanslarında çalışır. Her biri I ve Q verileriyle genlik modüle edilip sonra toplanan, 90 derece faz farklı iki sinüs dalgası, taşıyıcı frekansta istenen her genlik ve fazı verir.
5. Darbeyi bir rezonatör üzerinden kübite gönderin. Darbeler, kübite kapasitif olarak bağlı bir mikrodalga rezonatöründen geçer. Rezonatör kübitten frekansça ayarsızdır.
6. Sürüşü belirli bir süre uygulayın. Sürüş altındaki kübitin doğal evrimi, bu süre geçtikten sonra tek kübitli bir kapıyı gerçekleştirir.
7. Birden çok kanalı eşzamanlı tutun. Çok kanallı bir AWG, kanallarını hassas biçimde denetlenen faz kaymalarıyla çalıştırabilir.
8. Kübiti kuantum ölçümüyle okuyun. Bu madde okuma donanımının nasıl yapıldığını anlatmaz.
9. Çıktıyı denetleyin. Bir AWG, test edilen bir cihazı besleyebilir ve sonucu analiz ederek doğru çalışmayı doğrulayabilir ya da bir arızayı bulabilir. Aynı denetimi kontrol zincirinde de uygulayın: ölçülen çıktı hedeflenen dalga biçimiyle uyuşmuyorsa durun ve kübiti çalıştırmadan önce arızayı bulun.

## Safety Notes

- Kriyojenik aşamalar: süperiletken kübitler oda sıcaklığının çok altına soğutulur. NIST programı 10 mK'lik bir aşamaya monte edilmiş bir kübiti anlatır. Kriyostatları yalnızca eğitimli personel, üreticinin prosedürlerine göre çalıştırır.
- Mikrodalga kontrol donanımı: bu madde kablolama, güç verme ya da işletim adımları sunmaz. Bu maddeye dayanarak kontrol elektroniği kurmayın ya da enerji vermeyin.
- Yetkinlik: kriyojenik ya da mikrodalga donanımında çalışmak, bu maddenin sağlamadığı eğitim ve gözetim gerektirir.

## Verification

- **Status:** draft
- **Tested by:** —
- **Date:** —

## Sources

- Superconducting quantum computing (CC-BY-SA-4.0, en)
- Arbitrary waveform generator (CC-BY-SA-4.0, en)
- In-phase and quadrature components (CC-BY-SA-4.0, en)
- Quantencomputer (CC-BY-SA-4.0, de)
- Flux Quantum Electronics (public-domain, en)
