# 📊 Дашборд экспертизы

## 🔴 Неготовые записи
```dataview
TABLE project, client, status, expert, created
FROM "projects"
WHERE status != "Готово" OR !expert
SORT created DESC
```

## ✅ Готовые записи
```dataview
TABLE project, client, expert, created
FROM "projects"
WHERE status = "Готово"
SORT created DESC
```