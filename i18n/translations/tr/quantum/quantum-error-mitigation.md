# Kuantum Hata Azaltma

> **Domain:** quantum | **Difficulty:** master | **Safety:** green

*Yalnızca başvuru materyalidir. Harekete geçmeden önce bu bilgileri birincil kaynaklar ve yetkin uzmanlarla doğrulayın. Bu madde tek bilgi kaynağı değildir.*

## Overview

Hata azaltma, gürültülü bir kuantum devresinin sonuçları üzerindeki gürültü etkisini düşürür. Bir devre kümesini çalıştırır ve ölçülen veriye son işlem uygular. Kuantum hata düzeltmesinin yaptığı gibi çalışma sırasında hataları düzeltmez; bu yüzden yalnızca gürültülü devrelerin sonucunu kullanabilir. Okuyucu, başlıca azaltma yöntemlerini adlandırabilecek, her birinin neyi varsaydığını söyleyebilecek ve her birinin ek ölçümlerde ne kadar maliyet getirdiğini belirtebilecektir.

## Prerequisites

- Kuantum hata düzeltmesi üzerine madde veya bu konuda çalışma bilgisi.
- Beklenen değer ile kuantum varyasyonel özdeğer çözücü (variational quantum eigensolver) gibi bir varyasyonel algoritma hakkında pratik bir fikir.
- Örneklenmiş veri için kuantum hesaplama ve istatistik eğitimi. Bu madde bu eğitimi sağlamaz.

## Materials & Tools

Yok. Bu madde yöntemleri anlatır ve yazılım, donanım veya işletim adımları vermez. Yöntemlerin kullandığı parçalar şunlardır:

- Gürültülü bir kuantum işlemci; NISQ makalesinin NISQ aygıtı dediği türden.
- Son işleme ve optimize edici için bir klasik işlemci.
- Tek bir devre yerine çalıştırılan bir devre kümesi.

## Procedure

1. Çıktısı beklenen değer olan bir devre seçin. Varyasyonel bir algoritmada kuantum işlemci, sistemin beklenen değerini bir gözlemlenebilir (çoğu zaman Hamiltoniyen) açısından hesaplar ve klasik bir optimize edici tahmini iyileştirir.
2. Tek bir devre değil, bir devre kümesi çalıştırın. Yöntemler, bu kümeyi çalıştırıp ölçülen veriyi son işleme tabi tutarak gürültünün etkisini azaltır.
3. Bir yöntem seçin. NISQ makalesi üç yöntem adlandırır: sıfır gürültü ekstrapolasyonu, simetri doğrulaması ve olasılıksal hata iptali.
4. Sıfır gürültü ekstrapolasyonu için devre gürültüsünü bilerek artırın ve sonuçları sıfır gürültü sınırına doğru ekstrapole edin. Yöntem, hataların gürültü düzeyiyle öngörülebilir biçimde ölçeklendiğini varsayar. Gürültülü veriye bir polinom ya da üstel fonksiyon uydurarak gürültüsüz sonucu çıkarın.
5. Simetri doğrulaması için her ölçülen sonucu sistemin bir korunum yasasıyla karşılaştırın; örneğin bir kimya probleminde parçacık sayısı ya da spin. Simetriyi ihlal eden sonucu atın ya da seçim sonrası (post-selection) yoluyla düzeltin.
6. Olasılıksal hata iptali için ideal işlemleri, donanımda çalıştırılabilen gürültülü işlemlerin doğrusal kombinasyonları olarak yazın. Örnekleme ek yükü genellikle hata oranıyla üstel olarak artar.
7. Maliyeti planlayın. Azaltma, azaltılmamış devreden daha fazla ölçüm gerektirir. Saflık destekli sıfır gürültü ekstrapolasyonu varyantı, geleneksel ekstrapolasyonun başarısız olduğu daha yüksek hata düzeylerine ulaşır; ancak ek ölçüm bedeli öder.

Bu madde için okunan kaynaklar hiçbir yöntemin ek yükü için bir sayı vermediğinden, burada da bir sayı verilmez. Okuyucu bu sayıyı birincil bir kaynaktan almalıdır.

## Safety Notes

- Bu maddede fiziksel bir tehlike anlatılmaz. Tehlike yanlış sonuçtur. Azaltılmış bir değer olduğundan daha kesin görünebilir ve her yöntem yalnızca kendi varsayımları içinde geçerlidir.
- Olasılıksal hata iptali yalnızca görece düşük gürültülü devrelere uygundur, çünkü örnekleme ek yükü hata oranıyla üstel olarak artar.
- Yöntem seçimi probleme ve donanıma göre uyarlanmalıdır. Sonuca güvenmeden önce birincil bir kaynakla karşılaştırın.

## Verification

- **Status:** draft
- **Tested by:** —
- **Date:** —

## Sources

- Noisy intermediate-scale quantum computing (CC-BY-SA-4.0, en)
- Quantum error correction (CC-BY-SA-4.0, en)
- Quantenfehlerkorrektur (CC-BY-SA-4.0, de)
- Variational quantum eigensolver (CC-BY-SA-4.0, en)
