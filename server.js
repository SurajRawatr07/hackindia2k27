
const express = require("express");
const crypto = require("crypto");

const app = express();
const PORT = process.env.PORT || 3000;
const NODE_ENV = process.env.NODE_ENV || "development";

app.use(express.json({ limit: "10kb" }));

// Request logging middleware
app.use((req, res, next) => {
  console.log(`${req.method} ${req.originalUrl}`);
  next();
});

// In-memory demo storage
const projects = new Map();

// Health route
app.get("/api/health", (req, res) => {
  res.json({
    status: "OK",
    environment: NODE_ENV,
    uptime: process.uptime(),
  });
});

// List projects with query filtering
app.get("/api/projects", (req, res) => {
  const { search, status } = req.query;

  let results = [...projects.values()];

  if (search) {
    results = results.filter((project) =>
      project.name.toLowerCase().includes(String(search).toLowerCase())
    );
  }

  if (status) {
    results = results.filter(
      (project) => project.status === String(status)
    );
  }

  res.json({ count: results.length, projects: results });
});

// Create project using request body
app.post("/api/projects", (req, res) => {
  const { name, description = "" } = req.body;

  if (typeof name !== "string" || !name.trim()) {
    return res.status(400).json({
      error: "Project name is required",
    });
  }

  const project = {
    id: crypto.randomUUID(),
    name: name.trim(),
    description: String(description),
    status: "active",
    createdAt: new Date().toISOString(),
  };

  projects.set(project.id, project);

  res.status(201).json({
    message: "Project created",
    project,
  });
});

// Get project by ID
app.get("/api/projects/:id", (req, res) => {
  const project = projects.get(req.params.id);

  if (!project) {
    return res.status(404).json({
      error: "Project not found",
    });
  }

  res.json({ project });
});

// Update project
app.patch("/api/projects/:id", (req, res) => {
  const project = projects.get(req.params.id);

  if (!project) {
    return res.status(404).json({ error: "Project not found" });
  }

  const { name, description, status } = req.body;

  if (name !== undefined) {
    if (typeof name !== "string" || !name.trim()) {
      return res.status(400).json({ error: "Invalid project name" });
    }
    project.name = name.trim();
  }

  if (description !== undefined) {
    project.description = String(description);
  }

  if (status !== undefined) {
    if (!["active", "completed"].includes(status)) {
      return res.status(400).json({ error: "Invalid status" });
    }
    project.status = status;
  }

  projects.set(project.id, project);
  res.json({ message: "Project updated", project });
});

// Delete project
app.delete("/api/projects/:id", (req, res) => {
  if (!projects.has(req.params.id)) {
    return res.status(404).json({ error: "Project not found" });
  }

  projects.delete(req.params.id);
  res.status(204).send();
});

// Unknown route handler
app.use((req, res) => {
  res.status(404).json({
    error: "Route not found",
    path: req.originalUrl,
  });
});

// Centralized error handler
app.use((err, req, res, next) => {
  console.error(err);

  if (res.headersSent) {
    return next(err);
  }

  res.status(err.status || 500).json({
    error: NODE_ENV === "production"
      ? "Internal server error"
      : err.message,
  });
});

app.listen(PORT, () => {
  console.log(`Express API running on http://localhost:${PORT}`);
});
