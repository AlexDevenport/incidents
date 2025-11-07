# Запуск fastapi
run-fastapi:
	uvicorn app.main:app --reload

# Запуск контейнера
build-docker:
	docker-compose up --build
# Остановка контейнера
stop-docker:
	docker-compose down
# Полностью очистить
clean-docker:
	docker-compose down -v --remove-orphans
	docker rmi incidents-web
# Пересобрать докер с чистой БД
rebuild-docker:
	docker-compose down -v --remove-orphans
	docker-compose up --build