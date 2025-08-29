<h1>Weather Django Project</h1>

<h2>About Weather App</h2>
<p><strong>Weather App</strong> is a Django 5.2 web application to add, delete, and view weather information for different cities.</p>
<p>The main page displays cards for all cities in the database. Weather data is fetched from the <a href="https://openweathermap.org/api">OpenWeatherAPI</a>.</p>

<hr>

<h2>Technologies:</h2>
<ul>
  <li>Python 3.12</li>
  <li>Django 5.2</li>
  <li>HTML + CSS + Bootstrap</li>
  <li>PostgreSQL</li>
  <li>OpenWeatherAPI</li>
  <li>Pytest</li>
</ul>

<hr>

<h2>Setup & Installation</h2>

<h2>PostgreSQL Setup</h2>
<ol>
  <li>Install PostgreSQL on your system.</li>
  <li>Log into PostgreSQL shell:
    <pre><code>psql -U postgres</code></pre>
  </li>
  <li>Create a new database and user:
    <pre><code>CREATE DATABASE weather_db;
CREATE USER weather_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE weather_db TO weather_user;</code></pre>
  </li>
</ol>
<p>After this, configure your database credentials in <code>.env</code> and then run migrations as described in the Setup section.</p>

<h2>Clone the repository</h2>
<pre><code>git clone https://github.com/HoleGod/weather-django.git
</code></pre>

<h3>Create a <code>.env</code> file in root folder then go to <code>cd weather-django</code>:</h3>
<pre><code>DB_NAME="YOUR_DB_NAME"
DB_USER="YOUR_DB_USER"
DB_PASSWORD="YOUR_DB_PASSWORD"
DB_HOST="HOST"
DB_PORT="PORT"
SECRET_KEY='YOUR_DJANGO_SECRET_KEY'
WEATHER_API_KEY='YOUR_API_KEY'
</code></pre>
<p><em>Note:</em> Obtain your API key from <a href="https://openweathermap.org/api">OpenWeatherAPI</a>.</p>
<h3>Create a virtual environment(optional) and install dependencies:</h3>
<pre><code>python -m venv venv
# Linux/Mac
source venv/bin/activate
# Windows
venv\Scripts\activate
pip install -r requirements.txt
</code></pre>

<h3>Apply migrations:</h3>
<pre><code>python manage.py makemigrations
python manage.py migrate
</code></pre>

<h3>Run the development server:</h3>
<pre><code>python manage.py runserver
</code></pre>
<p>Open <a href="http://127.0.0.1:8000">http://127.0.0.1:8000</a> in your browser.</p>

<h3>Run tests:</h3>
<pre><code>python manage.py test
</code></pre>

<hr>

<h3>Creating superuser to access admin panel</h3>
<pre> 
<code>python(or python3) manage.py superuser</code>
</pre>
<hr>

<h2>Routes Overview</h2>
<table border="1" cellpadding="5" cellspacing="0">
  <tr>
    <th>Route</th>
    <th>Method(s)</th>
    <th>Description</th>
  </tr>
  <tr>
    <td><code>/weather/</code></td>
    <td>GET, POST</td>
    <td>Main page showing all weather entries and add city form</td>
  </tr>
  <tr>
    <td><code>/weather/add</code></td>
    <td>POST</td>
    <td>Fetch weather from external API and add city to database</td>
  </tr>
  <tr>
    <td><code>/weather/delete/{city}</code></td>
    <td>POST</td>
    <td>Delete weather entry for a specific city</td>
  </tr>
  <tr>
    <td><code>/weather/weather_info/{city}</code></td>
    <td>GET, POST</td>
    <td>Show details for a specific city, with add form</td>
  </tr>
  <tr>
    <td><code>/admin/</code></td>
    <td><code>NONE</code></td>
    <td>Admin Dashboard</td>
</table>

<hr>
<br>
<p style="text-align:center">
    <img src="img/homme.png" alt="Home" style="max-width:80%; border:1px solid #ccc; border-radius:8px; box-shadow:0 4px 10px rgba(0,0,0,0.1);">
</p>
<p style="text-align:center"><em>Figure: Home page</em></p>

<hr>
<br>
<p style="text-align:center">
    <img src="img/weather_info.png" alt="Home" style="max-width:80%; border:1px solid #ccc; border-radius:8px; box-shadow:0 4px 10px rgba(0,0,0,0.1);">
</p>
<p style="text-align:center"><em>Figure: Weather detail page</em></p>
