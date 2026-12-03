# Dribble
## Case Study: Dribble Clone

Date:03-12-2026

## AIM:
To create a simplified clone of Dribbble (https://dribbble.com/) landing page.

## DESIGN STEPS:
Step 1:
Clone the repository from GitHub.

Step 2:
Create Django Admin project.

Step 3:
Create a New App under the Django Admin project.

Step 4:
Design a navigation bar with links: Inspiration, Find Work, Learn Design, Go Pro, Sign In, Sign Up.

Step 5:
Add a catchy headline with a search bar.

Step 6:
Use <div> containers for each dribbble shot thumbnail.

Step 7:
Include designer name and likes count below each image.

Step 8:
Include text like “Find your next design inspiration” with a button (“Join Dribbble” or “Explore”).

Step 9:
Create a footer with your name and register number.

Step 10:
Publish the website in the LocalHost.

## PROGRAM :
```
{% load static %}
<!DOCTYPE html>
<html>
<head>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Dribbble Clone</title>
  <link rel="stylesheet" href="{% static 'style.css' %}">
</head>
<body>
  <nav>
    <div class="logo">dribbble</div>
    <div class="links">
      <a href="#">Inspiration</a><a href="#">Find Work</a>
      <a href="#">Learn Design</a><a href="#">Go Pro</a>
      <a href="#">Sign In</a><a href="#" class="btn">Sign Up</a>
    </div>
  </nav>

  <header class="hero">
    <h1>Discover the world's top designers</h1>
    <input type="text" placeholder="Search for inspiration...">
  </header>

  <section class="grid">
    {% for s in shots %}
    <div class="shot">
      <img src="{{ s.img }}" alt="shot">
      <div class="info"><span>{{ s.designer }}</span><span>❤ {{ s.likes }}</span></div>
    </div>
    {% endfor %}
  </section>

  <section class="cta">
    <h2>Find your next design inspiration</h2>
    <a href="#" class="btn">Join Dribbble</a>
  </section>

  <footer>Name: VISHALINI A | Register No: 26018289</footer>
</body>
</html>
```
## OUTPUT:

<img width="1920" height="1080" alt="Screenshot (48)" src="https://github.com/user-attachments/assets/98021841-dd79-45e2-806f-7344a4a5b84f" />
<img width="1920" height="1080" alt="Screenshot (49)" src="https://github.com/user-attachments/assets/efe4887e-27d8-4e5c-b397-7598bf52fb76" />

## RESULT:
The project for responsive web design in creating a clone of dribble.com is completed successfully.
