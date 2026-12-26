const express = require("express");
const bcrypt = require("bcrypt");
const jwt = require("jsonwebtoken");
const cookieParser = require("cookie-parser");

const app = express();

app.use(express.json());
app.use(cookieParser());

const PORT = process.env.PORT || 3000;
const JWT_SECRET = process.env.JWT_SECRET;

if (!JWT_SECRET) {
  throw new Error("JWT_SECRET environment variable is required");
}

// Demo storage. Use a database in production.
const users = new Map();
let nextUserId = 1;

// Register user with secure password hashing
app.post("/api/signup", async (req, res) => {
  try {
    const { email, password } = req.body;

    if (!email || typeof password !== "string" || password.length < 8) {
      return res.status(400).json({
        error: "Valid email and password of at least 8 characters required",
      });
    }

    const normalizedEmail = email.trim().toLowerCase();

    if (users.has(normalizedEmail)) {
      return res.status(409).json({ error: "Account already exists" });
    }

    const passwordHash = await bcrypt.hash(password, 12);

    const user = {
      id: nextUserId++,
      email: normalizedEmail,
      passwordHash,
    };

    users.set(normalizedEmail, user);

    return res.status(201).json({
      message: "Account created successfully",
      user: { id: user.id, email: user.email },
    });
  } catch {
    return res.status(500).json({ error: "Signup failed" });
  }
});

// Sign in and issue an HTTP-only cookie
app.post("/api/login", async (req, res) => {
  try {
    const { email, password } = req.body;
    const user = users.get(String(email || "").trim().toLowerCase());

    if (!user || !(await bcrypt.compare(password || "", user.passwordHash))) {
      return res.status(401).json({ error: "Invalid email or password" });
    }

    const token = jwt.sign(
      { sub: String(user.id) },
      JWT_SECRET,
      { expiresIn: "1h" }
    );

    res.cookie("auth_token", token, {
      httpOnly: true,
      secure: process.env.NODE_ENV === "production",
      sameSite: "lax",
      maxAge: 60 * 60 * 1000,
      path: "/",
    });

    return res.json({
      message: "Login successful",
      user: { id: user.id, email: user.email },
    });
  } catch {
    return res.status(500).json({ error: "Login failed" });
  }
});

// Authentication middleware
function authenticate(req, res, next) {
  const token = req.cookies.auth_token;

  if (!token) {
    return res.status(401).json({ error: "Authentication required" });
  }

  try {
    req.user = jwt.verify(token, JWT_SECRET);
    next();
  } catch {
    return res.status(401).json({ error: "Invalid or expired session" });
  }
}

// Protected dashboard route
app.get("/api/dashboard", authenticate, (req, res) => {
  res.json({
    message: "Welcome to your private dashboard",
    userId: req.user.sub,
  });
});

// Logout
app.post("/api/logout", (req, res) => {
  res.clearCookie("auth_token", {
    httpOnly: true,
    secure: process.env.NODE_ENV === "production",
    sameSite: "lax",
    path: "/",
  });

  res.json({ message: "Logged out successfully" });
});

app.listen(PORT, () => {
  console.log(`Authentication server running on port ${PORT}`);
});
