![SQL Sales Analytics — portfolio cover](./assets/cover.svg)

[English version](./README.en.md)

<div align="center">

<sub>SALES ANALYTICS · 04 · RUSLAN RAZUDALOV</sub>

# SQL Sales Analytics

Анализ динамики выручки и привлечения новых B2B-клиентов с использованием SQL и Power BI.

![SQL](https://img.shields.io/badge/SQL-336791?style=flat-square) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square) ![Power BI](https://img.shields.io/badge/Power%20BI-B8860B?style=flat-square)

**Динамика выручки · Новые B2B-клиенты**

**[Открыть проект с SQL-запросами (Word)](./%D0%9F%D0%A0%D0%9E%D0%95%D0%9A%D0%A2%202%20SQL%20.docx)** · [Все проекты](https://github.com/RuslanRoff)

</div>

---

## О проекте

Самостоятельный аналитический pet-проект, направленный на исследование динамики продаж и привлечения корпоративных клиентов на основе данных интернет-магазина.

## Технологический стек

- SQL (PostgreSQL)
- Power BI
- Data Visualization
- Sales Analytics
- Customer Analytics

## Использованные SQL-конструкции

- LEFT JOIN
- CTE (WITH)
- GROUP BY
- ORDER BY
- SUM, COUNT, MIN
- ROUND
- DATE_TRUNC
- Преобразование типов данных
- Фильтрация и агрегация данных

## Аналитические задачи

### 1. Динамика выручки

- Объединение данных о заказах, товарах и покупательских корзинах.
- Расчёт выручки с учётом количества товаров и скидок.
- Агрегация выручки по месяцам.
- Визуализация динамики в Power BI.

### 2. Динамика привлечения B2B-клиентов

- Сегментация клиентов по категории Corporate.
- Определение даты первого заказа каждого клиента.
- Расчёт количества новых клиентов по месяцам.
- Визуализация динамики привлечения.

## Результаты исследования

- Выявлены колебания выручки и общая тенденция к её росту.
- Обнаружена тенденция к снижению количества новых корпоративных клиентов.
- Определены направления для дальнейшего исследования эффективности привлечения клиентов.

## Визуализация результатов

### Динамика выручки

![Revenue dynamics](./%D0%9F%D1%80%D0%BE%D0%B5%D0%BA%D1%82%202%20SQL%20%D0%B2%D0%B8%D0%B7%D1%83%D0%B0%D0%BB%201.png)

### Динамика привлечения B2B-клиентов

![B2B customer acquisition](./%D0%9F%D1%80%D0%BE%D0%B5%D0%BA%D1%82%202%20SQL%20%D0%B2%D0%B8%D0%B7%D1%83%D0%B0%D0%BB%202.png)

---

## Техническая документация

Запросы используют синтаксис PostgreSQL: DATE_TRUNC, приведение типов, LEFT JOIN, агрегирование и CTE. Для выполнения необходим доступ к исходной схеме `sql` и соответствующим таблицам. Исходная база не включена в репозиторий.

## Рекомендации бизнесу

Исследовать вклад количества заказов, среднего чека и скидок в динамику выручки. Снижение привлечения корпоративных клиентов проверить по каналам, сезонности и полноте истории заказов. Первый наблюдаемый заказ не обязательно является первым заказом за всю историю клиента.

## Автор

**Руслан Разудалов · Data Analyst**

[GitHub](https://github.com/RuslanRoff) · [Telegram](https://t.me/Feriet33)

### Другие проекты

- [GameDev Product Analytics](https://github.com/RuslanRoff/gamedev-product-analytics)
- [Power BI Financial Dashboard](https://github.com/RuslanRoff/power-bi-financial-dashboard)
- [E-commerce Unit Economics](https://github.com/RuslanRoff/ecommerce-unit-economics)
