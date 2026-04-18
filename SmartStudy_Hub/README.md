# SmartStudy Hub

SmartStudy Hub is a web application designed for students of RNS Institute of Technology to access previous year question papers and important questions. This platform aims to enhance the study experience by providing easy access to valuable resources.

## Features

- **User Authentication**: Secure login and registration for students and admins.
- **Admin Dashboard**: A dedicated dashboard for administrators to manage question papers and user accounts.
- **Premium Section**: Exclusive content available for premium users, including additional resources and study materials.
- **User-Friendly Interface**: A clean and modern UI to facilitate easy navigation and access to study materials.

## Project Structure

```
SmartStudy_Hub/
├── SmartStudy_Hub/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── papers/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── migrations/
│   │   └── __init__.py
│   ├── models.py
│   ├── tests.py
│   └── views.py
├── users/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── migrations/
│   │   └── __init__.py
│   ├── models.py
│   ├── tests.py
│   └── views.py
├── static/
│   └── css/
│       └── style.css
├── templates/
│   ├── admin/
│   ├── base.html
│   └── index.html
├── manage.py
└── requirements.txt
```

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd SmartStudy_Hub
   ```

2. Install the required packages:
   ```
   
   ```pip install -r requirements.txt

3. Run migrations:
   ```
   python manage.py migrate
   ```

4. Start the development server:
   ```
   python manage.py runserver
   ```

## Usage

- Access the application at `http://127.0.0.1:8000/`.
- Register for an account or log in to access the available resources.
- Admins can manage content through the admin dashboard.

## Contributing

Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.

## License

This project is licensed under the MIT License.