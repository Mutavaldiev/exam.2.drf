# Evently — Event Management Platform
## Technical Assignment

### Project Goal
Develop a REST API using **Django REST Framework (DRF)** for an event platform where users can discover events and book tickets, while organizers can create and manage their events.

### User Roles
- **Regular user:** Register, log in/out, manage their profile, browse/search events, book tickets, view and cancel their own bookings.
- **Organizer:** All regular-user actions, plus create, publish, update and delete their own events; view bookings and participants of their own events.
- **Administrator:** Manage users, events, bookings and event categories.

### Core Requirements

**1. Authentication and profiles**
- Implement JWT registration, login, logout/token invalidation and token refresh.
- Use unique email addresses.
- Users can view and update their own profiles but cannot change their own role or permissions.

**2. Events and categories**
- Each event must include a title, description, category, location, start/end date and time, ticket price, total ticket quantity, organizer and publication status.
- Organizers can manage only their own events.
- Regular users can view published events only.
- Administrators can manage event categories.

**3. Ticket bookings**
- Authenticated users can book one or more tickets for published future events.
- Store the user, event, ticket quantity, total price, booking date and status.
- Calculate the total price on the server.
- Do not allow bookings when tickets are unavailable or the requested quantity is invalid.
- Users can view/cancel only their own bookings; organizers can view bookings for their own events.
- Cancelled tickets must be returned to the available ticket count. Available tickets must never become negative.

**4. Permissions**
- Implement role-based and custom permissions, including object-level permissions.
- Prevent users from editing other users' profiles or viewing private bookings.
- Prevent organizers from editing or deleting another organizer's events.
- Restrict category management to administrators.

**5. API implementation**
- Use **APIView**, **Generic Views / GenericAPIView**, and **ViewSets** appropriately.
- Provide endpoints for authentication, profiles, events, bookings and categories.
- Implement CRUD operations where applicable.

**6. Filtering and pagination**
- Events: filter by category, location, date and price; search by title/description; order by date or price.
- Bookings: filter by status/event and order by booking date.
- Add pagination to relevant list endpoints.

**7. Documentation and quality**
- Document all endpoints with **Swagger / OpenAPI**, including request/response data, parameters, status codes and authentication/permission requirements.
- Validate input and return appropriate HTTP status codes and clear error messages.
- Use serializers, a relational database and environment variables for sensitive settings.
- Include a `README.md` with setup instructions and documentation links.

### Expected Result
A working API where users can register, find events and book tickets; organizers can manage their own events and participants; and permissions prevent unauthorized actions and invalid bookings. All required endpoints must be documented and testable through Swagger.

---

# Evently — Платформа управления мероприятиями
## Техническое задание

### Цель проекта
Разработать REST API на **Django REST Framework (DRF)** для платформы мероприятий, где пользователи могут находить мероприятия и бронировать билеты, а организаторы — создавать и управлять своими мероприятиями.

### Роли пользователей
- **Обычный пользователь:** регистрация, вход/выход, управление своим профилем, просмотр и поиск мероприятий, бронирование билетов, просмотр и отмена собственных бронирований.
- **Организатор:** все возможности обычного пользователя, а также создание, публикация, изменение и удаление собственных мероприятий; просмотр бронирований и участников своих мероприятий.
- **Администратор:** управление пользователями, мероприятиями, бронированиями и категориями мероприятий.

### Основные требования

**1. Аутентификация и профили**
- Реализовать JWT-регистрацию, вход, выход/аннулирование токена и обновление токена.
- Email должен быть уникальным.
- Пользователи могут просматривать и изменять собственные профили, но не могут самостоятельно менять свою роль или права доступа.

**2. Мероприятия и категории**
- Каждое мероприятие должно содержать название, описание, категорию, место проведения, дату и время начала/окончания, цену билета, общее количество билетов, организатора и статус публикации.
- Организаторы могут управлять только собственными мероприятиями.
- Обычные пользователи видят только опубликованные мероприятия.
- Администраторы могут управлять категориями мероприятий.

**3. Бронирование билетов**
- Авторизованные пользователи могут бронировать один или несколько билетов на опубликованные будущие мероприятия.
- Сохранять пользователя, мероприятие, количество билетов, общую стоимость, дату и статус бронирования.
- Общую стоимость рассчитывать на сервере.
- Запрещать бронирование при отсутствии билетов или некорректном количестве.
- Пользователи могут просматривать и отменять только собственные бронирования; организаторы — бронирования своих мероприятий.
- При отмене билеты возвращаются в доступное количество. Количество доступных билетов не должно становиться отрицательным.

**4. Права доступа**
- Реализовать permissions на основе ролей, custom permissions и object-level permissions.
- Запретить изменение чужих профилей и просмотр чужих приватных бронирований.
- Запретить организаторам изменять или удалять мероприятия других организаторов.
- Управление категориями доступно только администраторам.

**5. Разработка API**
- Использовать **APIView**, **Generic Views / GenericAPIView** и **ViewSets**.
- Создать endpoint для аутентификации, профилей, мероприятий, бронирований и категорий.
- Реализовать CRUD-операции там, где это необходимо.

**6. Фильтрация и пагинация**
- Мероприятия: фильтрация по категории, месту, дате и цене; поиск по названию/описанию; сортировка по дате или цене.
- Бронирования: фильтрация по статусу/мероприятию и сортировка по дате бронирования.
- Добавить пагинацию для подходящих endpoint со списками.

**7. Документация и качество**
- Документировать все endpoint с помощью **Swagger / OpenAPI**, включая данные запросов/ответов, параметры, HTTP-коды и требования к аутентификации/правам доступа.
- Реализовать валидацию данных и возвращать подходящие HTTP-коды и понятные сообщения об ошибках.
- Использовать serializers, реляционную базу данных и переменные окружения для конфиденциальных настроек.
- Добавить `README.md` с инструкцией по запуску и ссылками на документацию.

### Ожидаемый результат
Рабочий API, в котором пользователи могут регистрироваться, находить мероприятия и бронировать билеты; организаторы — управлять своими мероприятиями и участниками; а система прав доступа предотвращает несанкционированные действия и некорректные бронирования. Все необходимые endpoint должны быть задокументированы и доступны для тестирования через Swagger.
