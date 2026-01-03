import pandas as pd
import numpy as np


def basic_statistics(df):
    """
    Veri setinin temel istatistiksel verilerini (ortalama, toplam, min, max) hesaplar.
    """
    if 'Tuketim_Litre' not in df.columns:
        return {"Hata": "Sütun bulunamadı."}

    stats = {
        'Ortalama_Tuketim_Litre': df['Tuketim_Litre'].mean(),
        'Toplam_Yillik_Tuketim_Litre': df['Tuketim_Litre'].sum(),
        'Maksimum_Tuketim_Litre': df['Tuketim_Litre'].max(),
        'Minimum_Tuketim_Litre': df['Tuketim_Litre'].min()
    }
    return stats


def analyze_seasonal(df):
    """
    Aylık bazda ortalama tüketimleri hesaplar (Mevsimsellik).
    """
    if 'Tarih' not in df.columns:
        return pd.Series(dtype='float64')

    df['Ay_Sira'] = df['Tarih'].dt.month
    df['Ay_Adi'] = df['Tarih'].dt.month_name()

    monthly_avg = df.groupby(['Ay_Sira', 'Ay_Adi'])['Tuketim_Litre'].mean().reset_index()
    monthly_avg = monthly_avg.sort_values('Ay_Sira').set_index('Ay_Adi')

    return monthly_avg['Tuketim_Litre']


def apply_saving_scenarios(df):
    """
    Tasarruf senaryolarını sütun olarak ekler.
    """
    df_scenarios = df.copy()
    df_scenarios['Senaryo_1_Basit_Onlem'] = df_scenarios['Tuketim_Litre'] * 0.85
    df_scenarios['Senaryo_2_Gri_Su'] = df_scenarios['Tuketim_Litre'] * 0.75
    df_scenarios['Senaryo_3_Kombine'] = df_scenarios['Tuketim_Litre'] * 0.65
    return df_scenarios


def calculate_savings_impact(base_total, scenario_total, price_per_m3=20):
    """
    Kurtarılan su miktarını ve parasal karşılığını hesaplar.
    """
    saved_liters = base_total - scenario_total
    saved_m3 = saved_liters / 1000.0
    saved_tl = saved_m3 * price_per_m3
    return saved_liters, saved_m3, saved_tl