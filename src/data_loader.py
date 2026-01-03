import pandas as pd
import numpy as np
import os


def load_data(file_path):
    """
    Belirtilen yoldan hane bazlı su tüketim verisini okur.
    Beklenen sütunlar: 'Tarih' ve 'Tuketim_Litre'.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"{file_path} bulunamadı. Lütfen veriyi 'data' klasörüne ekleyin.")

    # Dosya uzantısına göre okuma
    if file_path.endswith('.csv'):
        df = pd.read_csv(file_path)
    elif file_path.endswith('.xlsx'):
        # Excel dosyası okuma
        df = pd.read_excel(file_path)
    else:
        raise ValueError("Sadece .csv veya .xlsx dosyaları desteklenir.")

    # Tarih formatını datetime'a çevirme ve sıralama
    if 'Tarih' in df.columns:
        df['Tarih'] = pd.to_datetime(df['Tarih'])
        df = df.sort_values('Tarih').reset_index(drop=True)
    else:
        print("Uyarı: 'Tarih' sütunu bulunamadı. Zaman serisi analizi doğru çalışmayabilir.")

    # Tüketim verisi kontrolü
    if 'Tuketim_Litre' not in df.columns:
        raise KeyError("Veri setinde zorunlu 'Tuketim_Litre' sütunu bulunamadı.")

    return df


def create_mock_data(save_path='data/ornek_veri.xlsx'):
    """
    Eğer elinde henüz veri yoksa, projenin test edilmesi için temsili bir yıllık veri seti üretir.
    """
    # 365 günlük veri (1 Yıl)
    dates = pd.date_range(start='2023-01-01', periods=365, freq='D')

    # Bolu ortalamasına yakın, günlük 4 kişilik hane tüketimi simülasyonu
    consumption = []
    for date in dates:
        # Temel tüketim, standart sapma ve mevsimsellik (yazın artış) ekleniyor
        base = 400
        noise = np.random.normal(0, 40)
        # Temmuz ve Ağustos'ta ortalamanın üzerine 50 litre ek tüketim varsayımı
        seasonality = 50 if date.month in [7, 8] else 0

        val = base + noise + seasonality
        consumption.append(max(0, val))  # Tüketim negatif olamaz

    df = pd.DataFrame({
        'Tarih': dates,
        'Tuketim_Litre': consumption,
        'Hane_Kisi_Sayisi': [4] * 365
    })

    # 'data' klasörü yoksa oluştur
    os.makedirs(os.path.dirname(save_path), exist_ok=True)

    df.to_excel(save_path, index=False)
    print(f"Örnek veri seti başarıyla oluşturuldu: {save_path}")
    return save_path
