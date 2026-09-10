# Plan: Ducofex Industries Apple-Style Premium Web Redesign

## 1. Mevcut Durum Analizi
- Projedeki `index.html` ve CSS dosyaları (`ducofex-theme.css`) incelendi. Şu anda Inter/Outfit fontları, standart radial gradient arka planlar, mavi/koyu gri renk paleti ve statik bir yapı bulunuyor.
- Kullanıcının sunduğu 30 maddelik yasaklı "vibecoded" listesine takılabilecek (radial gradient, Inter fontu, soft corner radius, bento grids vb.) unsurlar mevcut.
- Sayfada akıcı scroll (smooth scroll) deneyimi ve Apple tarzı donanım etkileşimi (3D) bulunmuyor.

## 2. Önerilen Değişiklikler ve Yenilikler

### 2.1. Tasarım Dili ve Renk Paleti (Light/Dark Mode)
- **Tema Butonu:** Açık/Koyu tema (Light/Dark Mode) geçiş butonu header'a eklenecek.
- **Dark Mode:** Arka plan `#0a0a0a` (Mat Siyah), Yüzeyler `#141414`, Vurgu Rengi `#4A72FF` (Logo Mavisi), Metinler `#F5F5F7`.
- **Light Mode:** Arka plan `#F5F5F7` (Buz Beyazı), Yüzeyler `#FFFFFF`, Vurgu Rengi `#2B58FF` (Daha Koyu Parlak Mavi), Metinler `#1D1D1F`.
- **Font:** "Inter/Geist/Space Grotesk" yasaklı olduğu için, Apple hissiyatını en iyi veren sistem fontu yığını (SF Pro, -apple-system, Helvetica Neue) kullanılacak.
- **Arayüz (UI) Kuralları:** Yasaklı 30 kurala kesinlikle uyulacak. 
  - Soft corner radius yok (Köşeler keskin, max 2px-4px). 
  - Gradient veya neon renk yok (Sadece solid renkler).
  - Drop shadow yok (Temiz ve net sınırlar).
  - Bol negatif boşluk (cesur, rahat ve nefes alan Apple tarzı layout).

### 2.2. Teknoloji & Animasyon Yığını
- **Lenis (Akıcı Scroll):** Web sitesinin kaydırma hissini yağ gibi akıcı (smooth) yapmak için projeye eklenecek.
- **Three.js (3D WebGL):** Sitenin odak noktasında, arka planda veya özel bir section'da render edilecek 3D sahne altyapısı kurulacak.
- **GSAP & ScrollTrigger:** 3D kameranın sayfa kaydırıldıkça model etrafında dönmesi (Mac Studio tarzı dis-assembly hissiyatı) ve metinlerin scroll'a duyarlı belirmesi için kullanılacak.
- **Anime.js:** Buton hover'ları, özel yazı efektleri (text-reveal) veya küçük mikro etkileşimler için sisteme dahil edilecek.

### 2.3. 3D Model Entegrasyonu (Geçici Model)
- Kendi CAD modeliniz henüz hazır olmadığı için, internetten açık kaynaklı bir endüstriyel model (örneğin glTF Sample Models reposundan teknik bir parça veya ücretsiz bir CNC/robot kolu .glb dosyası) çekilecek.
- Kod modüler yazılacak. CAD çiziminiz (.glb formatında) hazır olduğunda, kodun içindeki `const modelUrl = '...'` kısmını değiştirerek saniyeler içinde kendi makinenizi siteye entegre edebileceksiniz.

### 2.4. Dosya Değişiklikleri
- `shared/web/website_v1/Option1/index.html`: DOM yapısı Three.js canvas'ını içine alacak, Lenis/GSAP kütüphanelerini CDN üzerinden yükleyecek şekilde temizlenecek.
- `shared/web/website_v1/Option1/css/ducofex-theme.css`: Kök dizine (root) Light/Dark mode CSS değişkenleri eklenecek. Yasaklı tasarımlar temizlenecek.
- `shared/web/website_v1/Option1/js/main-3d.js` (Yeni Dosya oluşturulacak): Lenis init, Three.js sahne kurulumu, GSAP ScrollTrigger animasyonları ve Anime.js mikro etkileşimleri tek bir modülde toplanacak.

## 3. Varsayımlar ve Kararlar
- Projeyi npm ile bir framework (React/Next.js) içerisine taşımadan, mevcut HTML/JS yapısı korunarak CDN üzerinden kütüphaneler dahil edilecek. Bu sayede FTP veya FileZilla ile direkt host'a atılabilir bir statik klasör yapısı korunacak.
- Tema değiştirici (Light/Dark toggle) kullanıcının tercihini hatırlaması için `localStorage`'a kaydedilecek.

## 4. Doğrulama Adımları
- Sayfa kaydırıldığında Lenis sayesinde akıcı bir hissiyat olup olmadığı test edilecek.
- Three.js modelinin ekrana başarıyla render edildiği ve scroll ile GSAP üzerinden hareket ettiği doğrulanacak.
- Light/Dark tema butonunun çalışıp çalışmadığı ve renk paletinin doğru uygulandığı kontrol edilecek.
- Arayüzün yasaklı 30 kuraldan (bento grids, inter font, neon colors, vb.) tamamen arınmış, "cesur ve rahat" bir Apple görünümüne kavuştuğu gözlemlenecek.