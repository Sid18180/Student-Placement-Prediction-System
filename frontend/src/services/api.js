const API_BASE = window.location.origin.includes(":5000") 
  ? "/api" 
  : "http://127.0.0.1:5000/api";

export const apiService = {
  // Health & Info
  async getHealth() {
    const res = await fetch(`${API_BASE}/health`);
    if (!res.ok) throw new Error("Backend server unavailable");
    return res.json();
  },

  // Dashboard Summary
  async getDashboard() {
    const res = await fetch(`${API_BASE}/dashboard`);
    if (!res.ok) throw new Error("Failed to load dashboard metrics");
    return res.json();
  },

  // Deep Analytics
  async getAnalytics() {
    const res = await fetch(`${API_BASE}/analytics`);
    if (!res.ok) throw new Error("Failed to load analytics data");
    return res.json();
  },

  // Students Management
  async getStudents(params = {}) {
    const query = new URLSearchParams();
    if (params.search) query.append("search", params.search);
    if (params.department && params.department !== "All") query.append("department", params.department);
    if (params.placement && params.placement !== "All") query.append("placement", params.placement);
    
    const res = await fetch(`${API_BASE}/students?${query.toString()}`);
    if (!res.ok) throw new Error("Failed to fetch students list");
    return res.json();
  },

  async getStudent(id) {
    const res = await fetch(`${API_BASE}/students/${id}`);
    if (!res.ok) throw new Error("Failed to fetch student record");
    return res.json();
  },

  async registerStudent(studentData) {
    const res = await fetch(`${API_BASE}/students`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(studentData)
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || "Failed to register student");
    return data;
  },

  async updateStudent(id, studentData) {
    const res = await fetch(`${API_BASE}/students/${id}`, {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(studentData)
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || "Failed to update student record");
    return data;
  },

  async deleteStudent(id) {
    const res = await fetch(`${API_BASE}/students/${id}`, {
      method: "DELETE"
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || "Failed to delete student");
    return data;
  },

  getExportStudentsUrl() {
    return `${API_BASE}/students/export`;
  },

  // ML Prediction
  async predictPlacement(features) {
    const res = await fetch(`${API_BASE}/predict`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(features)
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || "Failed to generate prediction");
    return data;
  },

  async getPredictionHistory() {
    const res = await fetch(`${API_BASE}/predictions/history`);
    if (!res.ok) throw new Error("Failed to fetch prediction history");
    return res.json();
  },

  async clearPredictionHistory() {
    const res = await fetch(`${API_BASE}/predictions/history`, {
      method: "DELETE"
    });
    return res.json();
  },

  // Model Performance
  async getModelMetrics() {
    const res = await fetch(`${API_BASE}/model/metrics`);
    if (!res.ok) throw new Error("Failed to fetch model metrics");
    return res.json();
  },

  async retrainModel() {
    const res = await fetch(`${API_BASE}/model/retrain`, {
      method: "POST"
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || "Failed to retrain model");
    return data;
  }
};
