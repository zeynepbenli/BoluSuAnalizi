import matplotlib.pyplot as plt
import seaborn as sns
import os
import pandas as pd

# Grafiklerin genel stil ve tema ayarları
sns.set_theme(style="whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)


def plot_daily_consumption(df, output_path='output/gunluk_tuketim.png'):
    """
    Günlük su tüketim verilerini zaman serisi grafiği olarak çizer ve kaydeder.
    """
    plt.figure()
    plt.plot(df['Tarih'], df['Tuketim_Litre'], label='Günlük Tüketim (L)', color='#4c72b0', alpha=0.7)
    plt.axhline(y=df['Tuketim_Litre'].mean(), color='red', linestyle='--', label='Yıllık Ortalama', linewidth=1.5)

    plt.title('Bolu Örnek Hane Günlük Su Tüketimi (Zaman Serisi)')
    plt.xlabel('Tarih')
    plt.ylabel('Tüketim (Litre)')
    plt.legend()
    plt.tight_layout()

    # Çıktı klasörü yoksa oluşturulur
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=300)
    plt.close()


def plot_scenarios(df_scenarios, output_path='output/senaryo_karsilastirma.png'):
    """
    Gerçek tüketim ile farklı tasarruf senaryolarını aylık bazda karşılaştıran grafik çizer.
    """
    # Veriyi aylık toplamlar haline getirerek daha temiz bir görünüm elde ediyoruz
    monthly = df_scenarios.set_index('Tarih').resample('M').sum(numeric_only=True)

    plt.figure()

    # Mevcut Durum Grafiği
    plt.plot(monthly.index, monthly['Tuketim_Litre'], label='Mevcut Durum', marker='o', linewidth=3, color='black')

    # Tasarruf Senaryoları
    plt.plot(monthly.index, monthly['Senaryo_1_Basit_Onlem'], label='Senaryo 1: Basit Önlemler (%15)', linestyle='--',
             color='#55a868')
    plt.plot(monthly.index, monthly['Senaryo_2_Gri_Su'], label='Senaryo 2: Gri Su Sistemi (%25)', linestyle='-.',
             color='#c44e52')
    plt.plot(monthly.index, monthly['Senaryo_3_Kombine'], label='Senaryo 3: Gelişmiş Kombine (%35)', linestyle=':',
             color='#8172b2')

    plt.title('Tasarruf Senaryolarının Aylık Toplam Tüketime Etkisi')
    plt.xlabel('Ay')
    plt.ylabel('Aylık Toplam Tüketim (Litre)')
    plt.legend(loc='upper right')
    plt.tight_layout()

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=300)
    plt.close()


def plot_seasonal_heatmap(df, output_path='output/aylik_ortalama_tuketim.png'):
    """
    Aylık ortalama su tüketimini sütun grafiği ile göstererek mevsimsel etkileri analiz eder.
    """
    # Ay isimlerini ekleme ve sıralama
    df['Ay'] = df['Tarih'].dt.month_name()
    ay_siralamasi = ['January', 'February', 'March', 'April', 'May', 'June',
                     'July', 'August', 'September', 'October', 'November', 'December']

    # Aylık ortalamaları hesapla ve sırala
    monthly_avg = df.groupby('Ay')['Tuketim_Litre'].mean().reindex(ay_siralamasi)

    plt.figure()
    sns.barplot(x=monthly_avg.index, y=monthly_avg.values, palette="rocket")

    plt.title('Aylara Göre Ortalama Günlük Su Tüketimi (Mevsimsellik Analizi)')
    plt.xlabel('Ay')
    plt.ylabel('Ortalama Tüketim (Litre)')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=300)
    plt.close()