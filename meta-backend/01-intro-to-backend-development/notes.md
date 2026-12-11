# Introduction to back-end development - Week 1

                                        **Monday 07/12/2026**

# How the internet works

**Network**: two or more devices (computers, phones, printers) connected so they can send data to each other. Connection can be by cable or Wi-Fi.

**Network switch**: a box with many cable ports. Devices plug into it. When one device sends data, the switch reads the destination address and sends the data only to that device, not to all of them. This is how a home or office network connects many devices efficiently.

**The internet**: a huge network made of many smaller networks connected together.

How it works, in short:

Address: every device has an IP address (like 142.250.185.78), similar to a house address.
Packets: data is cut into small pieces called packets. Each packet carries the sender's and receiver's addresses.
Router: a device that connects your network to other networks and chooses the path packets take to reach their destination.
ISP: your Internet Service Provider connects your router to the wider internet.
DNS: converts names like google.com into IP addresses, so you don't have to remember numbers.
Client and server: your browser (client) requests a page; a server somewhere sends it back as packets, and your device reassembles them.

**Switch vs router**: a switch connects devices inside one network; a router connects different networks (e.g., yours to the internet).

The precise detail:

Switches link devices within one network. Chaining switches just makes that one network bigger.
Routers link separate networks to each other. This is what actually forms the internet.

So in practice, the internet is networks (built with switches) joined by routers. 
switch = devices inside a network; router = connects different networks

**Server:** a computer that waits for requests and sends back a response. It runs a program (server software) that is always on and always listening.

**Client:** the device that makes the request (your browser, phone app).

**Request/response:** you open google.com → your browser sends a request → the server finds the page → sends it back → your browser shows it.

**Servers**: any computer can be a server. Real ones are usually powerful machines in data centers, running 24/7.
Web server: sends web pages (e.g., Nginx, Apache)
Application server: runs the back-end logic
Database server: stores and returns data
File server, mail server, etc.

**Back-end developer's role**: write the code that runs on the server. It receives requests, applies logic, talks to the database, and sends back responses.
Hosting: you can run your own server, rent one, or use the cloud (AWS, Azure, Google Cloud)

**Data Centers**: a building (or room) full of servers and the equipment that keeps them running 24/7.
**Why it exists**: running servers at home or in an office is unreliable and costly. A data center provides stable power, fast internet, security, and maintenance in one place.

**Who uses them**: companies either own one or rent space. Cloud providers (AWS, Azure, Google Cloud) run huge data centers worldwide, and you rent their servers.

Key idea: data centers are where servers physically live. A server is one computer; a data center is the facility holding thousands of them.

# web server functions : 
website storage and administration, data storage, security and managing emails, handling web request. 
**Serving content**: sends static files (HTML, CSS, JS, images) to the browser.
**Running dynamic content**: passes requests to application code (PHP, Python, Node.js), which builds the page, then returns it.
**HTTP/HTTPS handling**: communicates using the HTTP protocol and encrypts traffic with SSL/TLS (HTTPS).
**Routing**: decides which file or application handles each URL.
**Logging**: records requests and errors, useful for debugging and monitoring.
**Load balancing**: spreads traffic across several servers so none is overloaded.
**Caching**: stores frequently requested content to respond faster.
**Access control**: authentication, permissions, blocking unwanted traffic. Access control is a security function: it decides who can access what.

It has two parts:

Authentication: verifying who the user is (login, password).
Authorization: deciding what that user is allowed to do (e.g., a regular user can view pages, an admin can edit them).

On a web server it also covers blocking certain IP addresses and restricting access to specific files or folders.
**Compression**: shrinks files (e.g., gzip) so pages load faster.
**Hosting multiple sites**: one server can serve several websites (virtual hosts).

# Websites and Webpages
**Webpage** is a file that displays : Image text, Videos and other content in the web browser
**Website** is a collection of webpages that link together
Working with webpages : 3 leading technologies HTML , CSS , JavaScript 

**Webpage vs website**

A webpage has its own URL (e.g., site.com/about).
A website's pages usually share one domain (site.com).
Web app: a website with interactive features and logic, like login or bookings (what back-end developers often build).

The 3 technologies

HTML: structure and content (headings, paragraphs, images, links). The skeleton.
CSS: appearance (colors, fonts, layout, spacing). The styling.
JavaScript: behavior (clicks, animations, updating content without reloading). The interactivity.

**Static vs dynamic pages**

Static: same file for everyone, sent as stored.
Dynamic: built by the server for each request, using code and database data (e.g., your account page).

Front-end vs back-end

Front-end: what runs in the browser (HTML, CSS, JavaScript).
Back-end: what runs on the server (logic, database, security).

# Web Browser
Web browser: a program that requests webpages from servers and displays them. Examples: Chrome, Firefox, Safari, Edge. It is the client in the client-server model.

**How it works, step by step**:

You enter a URL (e.g., https://google.com).
DNS lookup: the browser finds the server's IP address for that domain name.
Request: the browser sends an HTTP/HTTPS request to that server.
Response: the server sends back files: HTML first, then CSS, JavaScript, images.
Rendering: the browser reads the files and builds the page:
HTML → structure
CSS → appearance
JavaScript → behavior
Display: the finished page appears on your screen.

**Other things a browser does**:

Runs JavaScript code.
Stores data locally (cookies, cache) to load pages faster and remember you.
Encrypts connections (HTTPS) and warns about unsafe sites.
Lets you open multiple tabs, keep bookmarks, and view history.

**Key idea**: the browser doesn't hold the website. It asks the server for it each time (or uses its cache) and turns the files into what you see.

# Introduction to HTTP
HTTP (HyperText Transfer Protocol): the set of rules a browser and a server use to communicate. Is a core operational Protocol of the World Wide Web. It enables the communication between web browsers and a web server that hosts the website. A protocol is just an agreed format for exchanging messages, like a common language.

**How it works: HTTP follows the request/response model**.

The client sends a request.
The server sends back a response.
Each exchange is independent. HTTP is stateless, meaning the server doesn't remember previous requests by default (cookies and sessions are used to add memory).

**A request contains**:

Method: the action wanted
GET: retrieve data (load a page)
POST: send data (submit a form)
PUT/PATCH: update data
DELETE: remove data
URL/path: what is requested (e.g., /about)
Headers: extra info (browser type, accepted language)
Body: data sent, if any (e.g., form content)

A response contains:

Status code: the result
200: OK
301: moved permanently (redirect)
404: not found
500: server error
Headers: extra info (content type, size)
Body: the content (HTML, JSON, image)

**HTTPS: HTTP plus encryption (TLS), so no one in between can read or alter the data. Always preferred over plain HTTP**.

Key idea: HTTP is the language of the web: the browser asks, the server answers, using methods and status codes.

**Web hosting**: a service that stores your website's files on a server connected to the internet 24/7, so anyone can access it. You rent space on the host's server (in a data center) instead of running your own.

**Common types**:

Shared: many sites on one server. Cheap, limited performance.
VPS: a virtual slice of a server, with more control.
Dedicated: a whole server for you.
Cloud: resources spread across many servers, scalable (AWS, Azure, Google Cloud).

**Who invented the internet**: no single person.

1960s-1969: the US Department of Defense's research agency (ARPA) built ARPANET, the first network to use packet switching, connecting a few universities.
1970s: Vint Cerf and Bob Kahn designed TCP/IP, the rules that let different networks connect. They are called "fathers of the internet".
1983: ARPANET switched to TCP/IP. This is considered the birth of the internet.

Why: to let researchers share information and computing resources, and to build a communication network that keeps working even if parts fail.

Don't confuse with the web: the World Wide Web (websites, browsers, HTTP, HTML) was invented by Tim Berners-Lee at CERN around 1989-1991. The internet is the network; the web is a service running on it.

# IP (Internet Protocol):
the rule system that gives every device an address and moves data packets from sender to receiver across networks.

**IP address**: a unique number identifying a device on a network, like a house address. Data needs it to know where to go and where it came from.

Two versions:

IPv4: four numbers from 0-255, e.g. 192.168.1.1. About 4.3 billion possible addresses, which have run out.
IPv6: longer, written in hexadecimal, e.g. 2001:0db8:85a3::8a2e:0370:7334. Practically unlimited addresses. Created to replace IPv4.

Public vs private:

Public IP: seen by the internet. Your router has one, given by your ISP.
Private IP: used inside your local network (e.g. 192.168.x.x). Your phone and laptop at home have these.

Static vs dynamic:

Dynamic: changes over time, assigned automatically (most home connections).
Static: fixed, usually used by servers.

**How it works with packets**: IP splits data into packets, puts the destination and source addresses on each, and routers forward them step by step. IP only delivers on a best-effort basis: it doesn't guarantee order or arrival. That is TCP's job (TCP/IP work together).

DNS link: you type google.com, DNS converts it to an IP address, and your browser connects to that address.

Key idea: IP = addressing and delivery; the IP address is how devices find each other.

# TCP (Transmission Control Protocol)

Connection-based: a connection is set up first (the "three-way handshake": SYN, SYN-ACK, ACK).
Reliable: every packet is acknowledged; lost ones are resent.
Ordered: packets are reassembled in the correct order.
Error-checked.
Slower, because of the extra checks.
Used for: web pages (HTTP/HTTPS), email, file downloads, anything where data must arrive complete.

# UDP (User Datagram Protocol)

Connectionless: sends packets without setting up a connection.
No guarantees: packets may be lost, duplicated, or arrive out of order.
Faster and lighter, with less overhead.
Used for: video calls, live streaming, online games, DNS lookups, where speed matters more than perfection.

Both are transport protocols: they sit on top of IP and decide how data is delivered between two devices. IP gets packets to the right address; TCP/UDP manage the delivery.

**TCP = reliable but slower; UDP = fast but unreliable. Choose based on what the application needs.**


# HTTP EXAMPLE

**Request (browser → server), asking for the /about page:**

    GET /about HTTP/1.1
    Host: example.com
    Accept: text/html

GET: the method (retrieve data)
/about: the path of the resource
HTTP/1.1: the protocol version
Host: which website on the server
Accept: the type of content the browser wants

**Response (server → browser):**

    HTTP/1.1 200 OK
    Content-Type: text/html
    Content-Length: 45

    <html><body><h1>About us</h1></body></html>

200 OK: status code (success)
Content-Type: what kind of data is being sent
Content-Length: its size in bytes
The blank line separates the headers from the body
The body is the actual content the browser renders

If the page doesn't exist, the first line of the response would be HTTP/1.1 404 Not Found.

**A POST example (submitting a login form):**

    POST /login HTTP/1.1
    Host: example.com
    Content-Type: application/x-www-form-urlencoded

    username=nikos&password=1234

Here the data goes in the body, not in the URL.

# Summary

In web communication, the browser (client) starts the exchange by requesting a page, and the web server waits for requests and sends back responses. When you type a URL and press Enter, the browser asks DNS to convert the domain name into the server's IP address, connects to that server, and sends an HTTP request. The server processes it, builds a response (HTML, CSS, JavaScript, data), and sends it back, and the browser renders it on screen. HTTP is the protocol that makes this possible: it defines the format of requests (methods like GET and POST) and responses (status codes like 200 and 404), so both sides understand each other. For a back-end developer, this cycle is the core of the job: you write the server-side code that receives the request, applies logic, works with the database, and returns the correct response.


                                                            **Tuesday 08/12/2026**

# Intro to HTML, CSS and Javascript

**HTML** is like the skeleton of a web page. It creates the basic structure and content, such as text, images, buttons, or in the example, the clock numbers or video player elements.

**CSS** is like the clothes and makeup for the skeleton. It styles the page by deciding how things look—colors, sizes, fonts, and where everything is placed on the screen.

**JavaScript** is like the brain that makes the page smart and interactive. It updates things dynamically, like making the clock show the current time every second or letting you play and pause a video when you click a button.


                                                        **Wednesday 09/12/2026**


# Deveveloper Tools

In a web browser with the dev tools we can inspect the HTML, CSS and JavaScript code. Trace HTTP requests to the web server , investigate performance issues and review security.

# Frameworks and Libraries

**Library:** a collection of ready-made code that you call when you need a specific job done. You control the program and use the library as a tool.

Example: requests (Python) sends HTTP requests; pandas handles data; React (JavaScript) builds user interfaces.

**Framework:** a ready-made structure for a whole application. It defines how the project is organized, and your code plugs into it. The framework decides when to call your code.

Examples: Django and Flask (Python), Express (JavaScript), Spring (Java).
A back-end framework typically handles routing (which URL runs which code), requests and responses, database connection, and security.

**The key difference**: who is in control

Library: you call the library.
Framework: the framework calls your code. This is called inversion of control.

Analogy:

Library = a toolbox: you pick a tool when you need it.
Framework = a pre-built house frame: the structure is fixed, and you fill in the rooms.

Quick comparison:

	                        Library	                                    Framework

Scope	                  One specific job	                      Whole application structure
Control	                       You	                              The framework
Flexibility	                  High	                              Lower, follows its rules
Example	                     requests	                          Django

Why it matters for you: back-end developers rarely start from zero. You use a framework for the structure and libraries for extra tasks, which saves time and avoids rewriting common code.
When you need a framework as a back-end developer:

Building a web application or API: handling many URLs, requests, users, and a database.
Working in a team: a framework gives a shared, standard structure.
Needing security basics (login, protection against common attacks) without writing them yourself.
Wanting to build fast instead of coding common features from scratch.

When you might skip it:

Small scripts or one-off tools (like your daily tasks).
Learning the fundamentals, where writing things yourself teaches more.
Very simple services where a framework adds more than you need.

Does a framework include libraries?

Both are true:

Built-in parts: a framework comes with its own core tools. Django is "batteries included": it ships with a database layer, user authentication, and an admin panel. Flask is "minimal": it gives only the basics (routing, requests, responses).
Your own choices: you can add external libraries to any framework, for example requests for calling other APIs, or a library for sending emails.

Rule of thumb:

Django: more included, less choosing, follows its conventions.
Flask: less included, more freedom to pick your own libraries.

Choosing a framework means accepting its structure. Choosing libraries is a separate decision you can make inside it.


# APIs and Services

API (Application Programming Interface): a set of rules that lets one program ask another program for data or actions, without knowing how the other works inside.
Service: a program that offers a function to others, reachable through an API. The weather service is the program; its API is how you talk to it.
Types of APIs, by who can use them:

Public (open): available to any developer, sometimes with a key (e.g., weather, maps).
Private (internal): used only inside one company.
Partner: shared only with specific business partners.

Types of APIs, by style:

REST: the most common. Uses HTTP methods (GET, POST...) on URLs, usually returns JSON.
SOAP: older, strict, uses XML. Found in banking and enterprise systems.
GraphQL: the client asks for exactly the fields it needs, in one request.

Key idea: an API is the agreed way programs talk to each other. As a back-end developer, you will both use APIs and build them. REST is the one to learn first.

1. Browser API (Web API)

Built into the browser. JavaScript uses it to control the browser or reach device features.
Examples:
DOM: read and change the page's HTML.
Fetch: send HTTP requests to servers.
Geolocation: get the user's location.
localStorage: save data in the browser.
It runs on the client side. You don't install anything.

2. REST API

Lets a client and a server exchange data over HTTP.
It uses URLs for resources and HTTP methods for actions:
GET /users → list users
POST /users → create a user
DELETE /users/5 → delete user 5
Usually returns JSON.
It is stateless: each request carries everything the server needs.
This is the API type you will build as a back-end developer.

3. Sensor-based API

Gives programs access to a device's hardware sensors.
Examples: GPS, accelerometer (movement), gyroscope (rotation), camera, microphone, light sensor.
Used by apps like maps, fitness trackers, and games that react to tilting the phone.
Available through the operating system (Android, iOS) and through browser APIs (e.g., Geolocation).

**An API connects components (e.g., front-end to back-end) or whole systems (your app to a payment service). It defines how they talk, so neither needs to know the other's internals. "API = bridge/entry point between components.**

# IDE Integrated Development Enviroment ( VScode)
is a software for building applications.



                                                    **Thursday 10/12/2026**

# What is Hyper Text Mark Up Language ( HTML)

TML (HyperText Markup Language) is the language that describes the structure of a web page: what is a heading, a paragraph, a link, an image. It doesn't do styling (that's CSS) or behavior (that's JavaScript).

**Elements and tags**

html

<p>Hello world</p>
<p> is the opening tag, </p> is the closing tag (note the /).
Together with the content between them, this is one element.
p stands for "paragraph" and tells the browser how to treat the text.

Attributes

Extra info placed inside the opening tag, as name="value".

html

<a href="https://example.com">Click me</a>
a = anchor (a link).
href = "hypertext reference", the destination.
The text between the tags is what the user sees.

Basic page skeleton
html
<!DOCTYPE html>
<html lang="en">
  <head>
    <title>My page</title>
  </head>
  <body>
    <h1>Welcome</h1>
  </body>
</html>
<!DOCTYPE html>: tells the browser "this is modern HTML".
<html>: wraps everything. lang helps screen readers and search engines.
<head>: info about the page (title, metadata). Not displayed on the page itself.
<body>: everything the user actually sees.

search for **Common elements for HTML**

Good habits

Always close tags and nest them properly: <p><b>text</b></p>, not <p><b>text</p></b>.
Use one <h1> per page.
Always write alt on images.
Indent nested elements so the code is readable.
Comments: <!-- this is ignored by the browser -->

**HTML SPECIFICATION**: The rule and structure for Elements and Tags. Is maintained by HTML Living Standard (WHATWG) = the official current standard.