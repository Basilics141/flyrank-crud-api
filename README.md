# Task API (CRUD)

FastAPI ile geliştirilmiş, bellek içi (in-memory) çalışan basit bir Yapılacaklar Listesi (To-Do) REST API projesi.

## Kurulum ve Çalıştırma

Projeyi kendi bilgisayarınızda çalıştırmak için:

```bash
pip install fastapi uvicorn
uvicorn main:app --reload
```

Sunucu çalıştıktan sonra tarayıcıdan `http://localhost:8000/docs` adresine giderek Swagger UI üzerinden tüm endpoint'leri test edebilirsiniz.

## API Endpoint Tablosu

| HTTP Metodu | Yol (Path) | Açıklama | Başarılı Durum Kodu |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | API adı, sürümü ve ana rotaları döner | `200 OK` |
| `GET` | `/health` | Sunucu sağlık kontrolü yapar | `200 OK` |
| `GET` | `/tasks` | Tüm görevleri listeler | `200 OK` |
| `GET` | `/tasks/{task_id}` | Belirtilen ID'ye sahip görevi döner | `200 OK` (`404` yoksa) |
| `POST` | `/tasks` | Yeni bir görev oluşturur | `201 Created` (`400` hatalıysa) |
| `PUT` | `/tasks/{task_id}` | Var olan bir görevi günceller | `200 OK` (`400` / `404`) |
| `DELETE` | `/tasks/{task_id}` | Belirtilen görevi siler | `204 No Content` (`404` yoksa) |

## Örnek `curl -i` Çıktısı

```bash
$ curl -i -X POST http://localhost:8000/tasks -H "Content-Type: application/json" -d '{"title":"Buy milk"}'

HTTP/1.1 201 Created
content-type: application/json

{"id":4,"title":"Buy milk","done":false}
```

## Swagger UI Ekran Görüntüsü

![Swagger UI](swagger.png)