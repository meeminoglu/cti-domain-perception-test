# CTI Domain Perception Test (Benzer Alan Adı Algı Testi)

[![en](https://img.shields.io/badge/lang-en-red.svg)](README.md)
[![tr](https://img.shields.io/badge/lang-tr-blue.svg)](README_TR.md)

<p align="center">
  <img src="demo.gif" alt="CTI Domain Perception Test Demo" width="600"/>
</p>

___

**CTI Domain Perception Test**, [dnstwister](https://dnstwister.report) gibi araçlardan elde edilen taklit alan adlarından hangilerinin gerçek anlamda birbirine çok benzer ve aldatıcı olduğunu ölçmek için geliştirilmiş bir komut satırı (CLI) aracıdır. Programın amacı insan gözünün ne kadar kolay aldatıldığını ölçmek değil, hangi lookalike domainlerin gerçekten yüksek görsel benzerliğe sahip olduğunu tespit etmektir.

---

## Özellikler

- **Hızlı Gösterim Simülasyonu:** Alan adlarını belirlediğiniz süre boyunca (varsayılan: `0.4s`) ekranda anlık göstererek gerçek hayat senaryolarını (hızlı göz gezdirme) simüle eder.
- **Orijinal Alan Adı Olasılığı:** Orijinal alan adının ekrana gelme oranını özelleştirebilirsiniz (varsayılan: `%30`). Test süresini kısaltmak için bu oranı düşürebilirsiniz.
- **Özelleştirilebilir Görünüm:** Alan adlarını altı çizili (`-u y`) veya normal metin (`-u n`) olarak terminalde ortalanmış biçimde gösterir.
- **Detaylı Sonuç Raporu:** Test sonunda kullanıcının orijinal zannettiği tehlikeli (fark edilmeyen) taklit alan adlarının listesini sunar.

---

## Kurulum

1. Repoyu klonlayın veya dosyaları indirin:
   ```bash
   git clone https://github.com/meeminoglu/cti-domain-perception-test.git
   cd cti-domain-perception-test
   ```

2. İlgili `dnstwister` CSV rapor dosyanızı proje dizinine ekleyin.

---

## Kullanım

### Temel Kullanım

Örnek bir dnstwister rapor dosyası ile testi başlatmak için:

```bash
python perception_test.py dnstwister_report_example.com.csv
```

### Parametreler ve Kullanım Seçenekleri

| Parametre | Kısa Yol | Açıklama | Varsayılan |
| :--- | :--- | :--- | :--- |
| `csv_file` | — | dnstwister CSV rapor dosyasının yolu *(Zorunlu)* | — |
| `--wait-time` | `-w` | Alan adının ekranda kalma süresi (saniye) | `0.4` |
| `--underline` | `-u` | Metnin altı çizili gösterimi (`y` veya `n`) | `y` |
| `--probability` | `-p` | Orijinal alan adının ekrana gelme olasılığı (`0-100`). | `30` |
| `--domain` | `-d` | Orijinal alan adı (csv dosyasından okunamadıysa zorunlu)| Otomatik |

#### Kullanım Örnekleri:

1. **Ekranda kalma süresini 0.2 saniyeye çıkarmak ve altı çizili formatı kapatmak için:**
   ```bash
   python perception_test.py dnstwister_report_example.com.csv -w 0.2 -u n
   ```

2. **Orijinal alan adının görünme olasılığını %50 yapmak için:**
   ```bash
   python perception_test.py dnstwister_report_example.com.csv -p 50
   ```

3. **Farklı isimdeki bir CSV dosyası için orijinal alan adını elle belirtmek:**
   ```bash
   python perception_test.py secmece.csv -d example.com
   ```

---

## CSV Formatı

Program, `Domain (Unicode)` sütun başlığını içeren CSV dosyalarını destekler. [dnstwister.report](https://dnstwister.report) tarafından üretilen raporlar doğrudan kullanılabilir. Hızlıca test edebilmeniz için örnek bir dosya (`dnstwister_report_example.com.csv`) repoda sunulmuştur.

---

## Test İşleyişi

1. Program çalıştırıldığında alan adı belirlediğiniz süre kadar ekranda görünür ve ardından ekran temizlenir.
2. Kullanıcıya şu seçenekler sunulur:
   - **`[1]` Original:** Ekranda gördüğünüz alan adının gerçek domain olduğunu düşünüyorsanız.
   - **`[2]` Lookalike:** Ekranda gördüğünüz alan adının sahte / taklit olduğunu düşünüyorsanız.
   - **`[P]` Pass:** Emin olamadıysanız pas geçebilirsiniz (pas geçilen taklit alan adları havuza geri eklenir).
   - **`[Q]` Exit:** Testi istediğiniz an sonlandırıp sonuç raporunu görüntüleyebilirsiniz.
3. Test tamamlandığında veya çıkış yapıldığında, orijinal alan adı sanılan tehlikeli taklit alan adları listelenir.

---

## Lisans

Bu proje [MIT Lisansı](LICENSE) ile lisanslanmıştır.
