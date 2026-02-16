---
title: Credit Card Fraud Detection
emoji: 💳
colorFrom: red
colorTo: blue
sdk: streamlit
app_file: src/app.py
pinned: false
---

# Credit Card Fraud Detection  
# Kredi Kartı Dolandırıcılık Tespiti

## Giriş

Bu proje, kredi kartı işlemlerinde dolandırıcılık vakalarını tespit etmeyi amaçlayan bir anomaly detection makine öğrenmesi çalışmasıdır. Amaç, normal ve anormal işlemleri ayırt ederek finansal kayıpları önleyebilecek bir tahmin sistemi geliştirmektir.

Proje, gerçek dünya finans verisi üzerinde uçtan uca bir veri bilimi pipeline’ı içermektedir.

---

## Veri Tanımı ve Amaç

Veri seti anonimleştirilmiş kredi kartı işlem özelliklerini içermektedir. Her satır bir finansal işlemi temsil eder.

**Hedef değişken:**

`Class`  
0 → normal işlem  
1 → dolandırıcılık

Amaç:

- anormal işlem tespiti  
- fraud riskini erken belirleme  
- finansal güvenliği artırma  
- anomaly detection pipeline kurma

---

## Workflow

1. Data loading  
2. Exploratory data analysis  
3. Imbalance handling  
4. Model training  
5. Evaluation  
6. Submission generation

---

## Submission

A Kaggle-compatible submission file was generated using the final Random Forest model.

The notebook produces:

`submission.csv`

This file can be uploaded directly to the competition leaderboard.

---

## Proje Sonucu

Random Forest modeli yüksek dengesiz veri ortamında dolandırıcılık işlemlerini başarıyla ayırt etmiştir. Model, finansal anomaly detection için uygulanabilir bir çözüm sunmaktadır.

---

## Gerçek Hayat Senaryosu

Bu sistem bankalar ve ödeme altyapıları tarafından gerçek zamanlı işlem izleme için kullanılabilir. Anormal davranışların erken tespiti finansal kayıpları ciddi şekilde azaltabilir.



##Demo
https://huggingface.co/spaces/abmias/credit-card-fraud-kaggleCOM
