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