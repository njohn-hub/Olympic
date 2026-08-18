# 🏅 Olympic Rings — Python Turtle

A simple Python graphics project that recreates the **Olympic rings symbol** using Python's built-in `turtle` graphics module.

The project demonstrates how to use Turtle to draw circles, change colors, control positioning, and create geometric patterns.

## 📸 Features

* 🏅 Draws five interlocking-style Olympic rings
* 🎨 Uses the traditional ring colors
* 🐢 Built with Python Turtle Graphics
* 📐 Uses precise positioning for the ring layout
* 🖌️ Customizable pen thickness and colors
* 🐍 Requires no external Python packages

## 🛠️ Technologies Used

* **Python 3**
* **Turtle Graphics**

The `turtle` module comes included with standard Python installations, so no additional packages are required.

## 📂 Project Structure

```text
olympic-rings/
│
├── main.py
└── README.md
```

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/your-username/olympic-rings.git
```

### 2. Navigate to the project

```bash
cd olympic-rings
```

### 3. Run the program

```bash
python main.py
```

On some Linux systems, you may need:

```bash
python3 main.py
```

## 🖥️ How It Works

The program creates a Turtle object:

```python
tr = turtle.Turtle()
```

The pen thickness is then configured:

```python
tr.pensize(5)
```

Each ring is created by moving the Turtle to a specific position and drawing a circle.

For example:

```python
tr.color("blue")
tr.penup()
tr.goto(-110, -25)
tr.pendown()
tr.circle(45)
```

### Understanding the commands

**`penup()`**

Moves the Turtle without drawing.

```python
tr.penup()
```

**`goto()`**

Moves the Turtle to a specific coordinate:

```python
tr.goto(-110, -25)
```

**`pendown()`**

Allows the Turtle to draw again:

```python
tr.pendown()
```

**`circle()`**

Draws a circle with the specified radius:

```python
tr.circle(45)
```

## 🎨 Ring Layout

The five rings are positioned approximately as follows:

```text
        🔵        ⚫        🔴

             🟡        🟢
```

The colors used are:

| Ring | Color     |
| ---- | --------- |
| 1    | 🔵 Blue   |
| 2    | ⚫ Black   |
| 3    | 🔴 Red    |
| 4    | 🟡 Yellow |
| 5    | 🟢 Green  |

## 🧠 Concepts Demonstrated

This project demonstrates several fundamental Python and Turtle concepts:

* Importing Python modules
* Creating Turtle objects
* Variables
* Functions provided by Turtle
* Pen control
* Screen coordinates
* Drawing circles
* Changing colors
* Positioning graphical objects
* Basic procedural programming

## 🎨 Customization

You can easily modify the thickness of the rings:

```python
tr.pensize(8)
```

Change the size of the rings:

```python
tr.circle(60)
```

Change the colors:

```python
tr.color("purple")
```

You can also change the positions using:

```python
tr.goto(x, y)
```

For example:

```python
tr.goto(-150, 0)
```

## 🔮 Future Improvements

Possible improvements include:

* [ ] Add a window title
* [ ] Add a custom background color
* [ ] Center the artwork automatically
* [ ] Add animation when drawing the rings
* [ ] Add smooth drawing transitions
* [ ] Add a reset button
* [ ] Add interactive controls
* [ ] Create reusable functions for drawing rings
* [ ] Add a GUI interface
* [ ] Improve ring overlap to more closely reproduce the official Olympic symbol

## 💡 Improved Code Structure

The current implementation repeats the same drawing operations for every ring.

A cleaner approach would be to create a reusable function:

```python
def draw_ring(color, x, y):
    tr.color(color)
    tr.penup()
    tr.goto(x, y)
    tr.pendown()
    tr.circle(45)
```

Then the rings can be created with:

```python
draw_ring("blue", -110, -25)
draw_ring("black", 0, -25)
draw_ring("red", 110, -25)
draw_ring("yellow", -55, -75)
draw_ring("green", 55, -75)
```

This makes the code shorter, easier to maintain, and easier to modify.

## 👨‍💻 Author

**John Ndungu**

Fullstack Developer passionate about building modern, functional, and user-friendly applications.

### Skills

* React
* JavaScript
* TypeScript
* Python
* Node.js
* Express.js
* Django
* Laravel
* MongoDB
* PostgreSQL
* Tailwind CSS

## 📄 License

This project is open source and available for educational and personal use.
