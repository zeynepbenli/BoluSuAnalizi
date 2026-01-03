# Modülleri projeye dahil ediyoruz
try:
    from src.data_loader import load_data, create_mock_data
    from src.analysis import basic_statistics, analyze_seasonal, apply_saving_scenarios, calculate_savings_impact
    from src.visualization import plot_daily_consumption, plot_scenarios, plot_seasonal_heatmap
except ImportError as e:
    print(f"Hata: Modüller yüklenemedi. Lütfen 'src' klasöründeki dosyaların adlarını kontrol edin. \nDetay: {e}")

import os


def main():
    """
    Projenin ana yürütücü fonksiyonu.
    """
    print("--- Bolu Hane Su Tüketimi Analiz Projesi Başlatılıyor ---")

    # 1. Klasör Kontrolleri
    if not os.path.exists('data'):
        os.makedirs('data')
    if not os.path.exists('output'):
        os.makedirs('output')

    data_path = 'data/ornek_veri.xlsx'

    # 2. Veri Hazırlığı
    if not os.path.exists(data_path):
        print("Bilgi: Veri dosyası bulunamadı, sizin için rastgele 1 yıllık veri üretiliyor...")
        create_mock_data(data_path)

    print(f"İşlem: {data_path} üzerinden veri okunuyor...")
    df = load_data(data_path)
    print(f"Başarılı: {len(df)} adet günlük kayıt işleme alındı.")

    # 3. İstatistik ve Analiz
    print("\n" + "=" * 30)
    print("      ANALİZ SONUÇLARI")
    print("=" * 30)

    stats = basic_statistics(df)
    print(f"Toplam Yıllık Su Tüketimi : {stats['Toplam_Yillik_Tuketim_Litre']:.2f} Litre")
    print(f"Günlük Ortalama Tüketim   : {stats['Ortalama_Tuketim_Litre']:.2f} Litre")
    print(f"En Yüksek Günlük Tüketim  : {stats['Maksimum_Tuketim_Litre']:.2f} Litre")

    # Senaryoları hesapla
    df_scenarios = apply_saving_scenarios(df)

    # Senaryo 2 (%25 Tasarruf) için parasal karşılık
    saved_l, saved_m3, saved_tl = calculate_savings_impact(
        stats['Toplam_Yillik_Tuketim_Litre'],
        df_scenarios['Senaryo_2_Gri_Su'].sum(),
        price_per_m3=20  # Bolu için varsayılan m3 fiyatı
    )

    print("\n--- Ekonomik Tasarruf Öngörüsü (%25 Tasarruf Hedefi) ---")
    print(f"Yıllık Kurtarılan Su Miktarı : {saved_m3:.2f} m3")
    print(f"Yıllık Tahmini Para Kazancı : {saved_tl:.2f} TL")

    # 4. Görselleştirme (Grafiklerin Çizilmesi)
    print("\n" + "=" * 30)
    print("    GRAFİKLER OLUŞTURULUYOR")
    print("=" * 30)

    try:
        plot_daily_consumption(df)
        plot_scenarios(df_scenarios)
        plot_seasonal_heatmap(df)
        print("Tamamlandı: Grafikler 'output/' klasörüne kaydedildi.")
    except Exception as e:
        print(f"Hata: Grafikler oluşturulurken bir sorun çıktı: {e}")

    print("\n>>> Analiz başarıyla bitti. 'output' klasörünü kontrol edin.")


if __name__ == "__main__":
    import os
    import subprocess
    from src.data_loader import load_data, create_mock_data
    from src.analysis import basic_statistics, apply_saving_scenarios, calculate_savings_impact
    from src.visualization import plot_daily_consumption, plot_scenarios, plot_seasonal_heatmap


    def main():
        print("--- Bolu Su Analiz Projesi (Mac Sürümü) ---")

        # Klasörleri oluştur
        if not os.path.exists('data'): os.makedirs('data')
        if not os.path.exists('output'): os.makedirs('output')

        data_path = 'data/ornek_veri.xlsx'

        # Veri dosyası yoksa oluştur
        if not os.path.exists(data_path):
            create_mock_data(data_path)

        # --- MAC İÇİN OTOMATİK FİNDER AÇMA ---
        print("\n[!] Finder açılıyor... Lütfen 'ornek_veri.xlsx' dosyasını düzenle.")
        print("[!] Verileri gir, KAYDET ve Excel'i KAPAT.")

        # Mac terminal komutu ile klasörü açar
        abs_data_path = os.path.abspath('data')
        subprocess.call(['open', abs_data_path])

        # Kullanıcıdan onay bekle
        input("\nExcel'i kaydedip kapattıysan, devam etmek için ENTER tuşuna bas...")

        # Analizi başlat
        try:
            df = load_data(data_path)
            stats = basic_statistics(df)
            df_scenarios = apply_saving_scenarios(df)
            plot_seasonal_heatmap(df)

            print("\n" + "=" * 30)
            print("ANALİZ TAMAMLANDI!")
            print(f"Toplam Tüketim: {stats['Toplam_Yillik_Tuketim_Litre']:.2f} L")
            print("Grafikler 'output' klasörüne eklendi.")
            print("=" * 30)

            # Analiz bitince grafiklerin olduğu klasörü de otomatik açalım
            subprocess.call(['open', os.path.abspath('output')])

        except Exception as e:
            print(f"Bir hata oluştu: {e}")


    if __name__ == "__main__":
        main()
        # Grafik Çizimi
        plot_daily_consumption(df)
        plot_scenarios(df_scenarios)
