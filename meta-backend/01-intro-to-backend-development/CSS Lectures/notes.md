# Introduction to back-end development - Week 2


                                              **Monday 14/12/2026**

# CSS Basics

**CSS (Cascading Style Sheets)** controls how HTML looks: colors, fonts, spacing, layout. HTML = structure, CSS = style.

h2 {
    color: greenyellow;
}

h2 is the selector: which elements to style.
color is the property: what to change.
greenyellow is the value: what to change it to.
property: value; is a declaration. It always ends with ;.
{ } hold all declarations for that selector.

Three ways to add CSS
External file (best, what you use): <link rel="stylesheet" href="style_AOG.css"/> in <head>
Internal: <style> ... </style> in <head>
Inline: <h2 style="color: red;">

Common properties

Property	                                       Example
color	                                    color: blue; (text color)
background-color	                        background-color: #f0f0f0;
font-size	                                font-size: 20px;
font-family	                              font-family: Arial, sans-serif;
text-align	                              text-align: center;
border	                                  border: 2px solid black;
width / height	                          width: 240px;

Every element is a box with 4 layers, from inside out:

content → padding → border → margin

padding: space inside, between content and border
margin: space outside, between this box and others

# Box model

Every element is a box with 4 layers, from inside out:

**content → padding → border → margin**

**padding**: space inside, between content and border
**margin**: space outside, between this box and others

**7. Units**

px: fixed pixels
%: relative to parent
em / rem: relative to font size

**8. Cascade rules**

When two rules conflict, the winner is decided by:

Specificity: id (#) beats class (.) beats element
Order: if equal, the later rule wins

# 1. What is document flow?

The normal flow is how the browser places elements on the page when you add no layout CSS. It reads your HTML from top to bottom, and places each element one after another, in the order you wrote them.

# 2. Block elements
Start on a new line.
Take the full width available, even if the text is short.
Stack vertically, one under another.
You can set width, height, margin and padding on all sides.

Common ones: <div>, <p>, <h1>-<h6>, <ul>, <li>, <section>

# 3. Inline elements
Do not start a new line. They sit next to each other, inside the text.
Take only as much width as their content.
width and height are ignored.
Top and bottom margins have no effect (left and right work).

Common ones: <span>, <a>, <b>, <strong>, <em>, <img>

# Example from assignment

<h2>Falafel <span>NEW</span></h2>

<h2> is block: it gets its own line.
<span> is inline: it stays on the same line as "Falafel".

**Changing the type** with display

css
#logo {
    display: block;
}

display: block; turns an element into a block.
display: inline; turns it into an inline.


                                                        **Wednesday 16/12/2026**
# Module 3
# UI Frameworks
**Working with Libraries**

When you deploying your app to a web server, you must include the libraries and frameworks with it, in order your app to execute when you run it.
Often libraries and frameworks called as dependencies.
A dependency is a piece of code (a library, package, or framework) written by someone else that your project needs in order to work.Your project depends on it. Remove it and your code breaks.

**Popular UI libraries**

React: the most popular. Builds UIs from reusable components. Made by Meta.
Vue: beginner-friendly and lightweight. Easy to learn, flexible to grow with.
Angular: a full framework by Google (not just a library). Comes with routing, forms, and more built in, so it's more structured and heavier.

Quick difference

React: focuses only on the UI, you add other tools as needed.
Vue: in the middle, simple but with an official ecosystem.
Angular: everything included, more rules to follow.

Remember: all three help you build UIs from components, so you don't write everything from scratch. 

Bootstrap is a CSS framework. It gives you ready-made styles and layout: buttons, navbars, forms, a grid system. It controls how things look.
React / Vue / Angular are JavaScript UI libraries/frameworks. They control how the UI behaves: components, data, state, updating the page when something changes.

# Including a library on a web page,


CDN (link from the internet)

A CDN (Content Delivery Network) hosts the library files on fast servers. You just point to them in your HTML. No install needed.

Example with Bootstrap:

html
<head>
  <!-- CSS goes in <head> -->
  <link rel="stylesheet"
        href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css">
</head>
<body>
  ...
  <!-- JS goes at the end of <body> -->
  <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</body>

Where each piece comes from

<link rel="stylesheet" href="...">: loads a CSS file.
<script src="...">: loads a JavaScript file.
href / src: the address of the file.
@5.3.3: the version, so your page doesn't break if a new version comes out.
.min: the minified (smaller) file.


**Remember**: CSS library goes in <head> with <link>, JavaScript library goes at the end of <body> with <script>.

**Package manager**: A package manager is a tool that downloads, installs, updates, and removes libraries (packages) for your project, and keeps track of them for you.What it does: nstalls a library with one command (e.g. npm install bootstrap).
Records it in package.json, so anyone can recreate your setup.
Handles transitive dependencies automatically (the ones your libraries need).
Manages versions, so updates don't break things unexpectedly.

Common ones: npm (comes with Node), yarn, pnpm.

# Introduction to responsive design

"Responsive design is an approach where a website automatically adjusts its layout and visuals to fit different screen sizes, like laptops, tablets, and mobile phones."

The three practices, with a short explanation each

Flexible grids: the layout uses relative units (like %, fr, vw) instead of fixed px, so columns stretch and shrink with the screen.
Fluid images: images scale inside their container and never overflow it. Usually done with max-width: 100%;.
Media queries: CSS rules that apply only when a condition is met, like a certain screen width. This is how you change the layout at specific sizes.

@media (max-width: 600px) {
  /* these styles apply only on screens 600px wide or smaller */
}

Remember: responsive design = flexible grids + fluid images + media queries.


**Fixed grid**: the content has a set width in px (e.g. a 960px container). On a bigger screen, the extra space goes into the margins on the sides. On a screen smaller than the container, it doesn't shrink, so the user has to scroll sideways. That's why it's the least responsive.Fixed grids are mostly old-style: they were common before phones, and today they're rarely used alone.
**Fluid grid**: widths use relative units like %, so columns stretch and shrink with the screen. Very flexible, but on huge screens, lines can become too wide and hard to read.Common modern pattern: a fluid layout with a max-width so it grows but stops at a comfortable size, e.g. width: 100%; max-width: 1200px;.
**Hybrid grid**: a mix. For example, a sidebar with a fixed width (250px) and a main area that fills the rest (1fr, or calc(100% - 250px)).Bootstrap uses a hybrid-like idea: a 12-column fluid grid inside containers that have fixed max-widths at each breakpoint.


                                                          **18/12/2026**


**Bootstrap components** to enhance a website's design and functionality.
<div class="container">
  <div class="row">
    <div class="col-6">Left</div>
    <div class="col-6">Right</div>
  </div>
</div>

**A badge** is a small label that sits next to text, like "New", "Sale" or a notification count.
<h2>Greek Salad <span class="badge bg-success">New</span></h2>
badge: turns the <span> into a small rounded label.
bg-success: the background color. Others: bg-primary (blue), bg-danger (red), bg-warning (yellow), bg-secondary (gray).

**Alerts**

An alert is a colored message box to tell the user something: success, error, warning.
<div class="alert alert-success" role="alert">
  Your order was placed!
</div>

alert: makes the div a message box.
alert-success: the color/meaning. Others: alert-danger (error), alert-warning, alert-info.
role="alert": not visual. It tells screen readers to announce the message.