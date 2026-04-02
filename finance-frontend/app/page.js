"use client";

import { useState } from "react";

function toJSON(value) {
  try {
    return JSON.stringify(value, null, 2);
  } catch {
    return String(value);
  }
}

export default function Home() {
  const [roleHeader, setRoleHeader] = useState("admin");
  const [status, setStatus] = useState("Ready");
  const [loading, setLoading] = useState(false);
  const [output, setOutput] = useState({
    message: "Use actions below to call backend APIs.",
  });

  const [userForm, setUserForm] = useState({ name: "", role: "viewer" });

  const [recordForm, setRecordForm] = useState({
    user_id: "",
    amount: "",
    type: "income",
    category: "",
    date: "",
    notes: "",
  });

  const [filters, setFilters] = useState({
    type: "",
    category: "",
    start_date: "",
    end_date: "",
  });

  const [updateId, setUpdateId] = useState("");
  const [updateForm, setUpdateForm] = useState({
    user_id: "",
    amount: "",
    type: "",
    category: "",
    date: "",
    notes: "",
  });

  const [deleteId, setDeleteId] = useState("");

  async function callApi(path, method = "GET", body) {
    setLoading(true);
    setStatus("Loading...");

    const headers = {
      "X-Role": roleHeader,
    };

    if (body) {
      headers["Content-Type"] = "application/json";
    }

    try {
      const response = await fetch(`/api${path}`, {
        method,
        headers,
        body: body ? JSON.stringify(body) : undefined,
      });

      let data;
      const contentType = response.headers.get("content-type") || "";
      if (contentType.includes("application/json")) {
        data = await response.json();
      } else {
        data = await response.text();
      }

      setOutput(data);

      if (!response.ok) {
        setStatus(`Error ${response.status}`);
        return;
      }

      setStatus(`Success ${response.status}`);
    } catch (error) {
      setOutput({ error: String(error) });
      setStatus("Network error");
    } finally {
      setLoading(false);
    }
  }

  function buildRecordCreateBody() {
    return {
      user_id: Number(recordForm.user_id),
      amount: Number(recordForm.amount),
      type: recordForm.type,
      category: recordForm.category,
      date: recordForm.date,
      notes: recordForm.notes,
    };
  }

  function buildRecordUpdateBody() {
    const body = {};

    if (updateForm.user_id.trim()) {
      body.user_id = Number(updateForm.user_id);
    }
    if (updateForm.amount.trim()) {
      body.amount = Number(updateForm.amount);
    }
    if (updateForm.type.trim()) {
      body.type = updateForm.type;
    }
    if (updateForm.category.trim()) {
      body.category = updateForm.category;
    }
    if (updateForm.date.trim()) {
      body.date = updateForm.date;
    }
    if (updateForm.notes.trim()) {
      body.notes = updateForm.notes;
    }

    return body;
  }

  function buildRecordQuery() {
    const params = new URLSearchParams();

    if (filters.type) {
      params.set("type", filters.type);
    }
    if (filters.category.trim()) {
      params.set("category", filters.category.trim());
    }
    if (filters.start_date.trim()) {
      params.set("start_date", filters.start_date.trim());
    }
    if (filters.end_date.trim()) {
      params.set("end_date", filters.end_date.trim());
    }

    const text = params.toString();
    if (!text) {
      return "/records";
    }

    return `/records?${text}`;
  }

  function clearFilters() {
    setFilters({
      type: "",
      category: "",
      start_date: "",
      end_date: "",
    });
  }

  function hasAnyFilter() {
    return Boolean(
      filters.type ||
        filters.category.trim() ||
        filters.start_date.trim() ||
        filters.end_date.trim()
    );
  }

  function handleGetRecords() {
    if (roleHeader === "viewer" && hasAnyFilter()) {
      setStatus("Viewer role cannot use filters");
      setOutput({
        error:
          "Viewer can only view unfiltered records. Use analyst or admin role for filtering.",
      });
      return;
    }

    callApi(buildRecordQuery(), "GET");
  }

  return (
    <main>
      <h1>Finance System Frontend</h1>

      <div className="section">
        <div className="row">
          <div>
            <label>Request Header Role (X-Role)</label>
            <select
              value={roleHeader}
              onChange={(e) => setRoleHeader(e.target.value)}
            >
              <option value="viewer">viewer</option>
              <option value="analyst">analyst</option>
              <option value="admin">admin</option>
            </select>
          </div>
        </div>

        <div className="actions">
          <button disabled={loading} onClick={() => callApi("/", "GET")}>
            Check API
          </button>
          <button disabled={loading} onClick={() => callApi("/summary", "GET")}>
            Get Summary
          </button>
          <button
            disabled={loading}
            onClick={() => callApi("/summary/details", "GET")}
          >
            Get Summary Details
          </button>
        </div>

        <p className="status">{status}</p>
      </div>

      <h2>Users</h2>
      <div className="section">
        <div className="actions">
          <button disabled={loading} onClick={() => callApi("/users", "GET")}>
            Get Users
          </button>
        </div>

        <div className="row">
          <div>
            <label>Name</label>
            <input
              value={userForm.name}
              onChange={(e) =>
                setUserForm({ ...userForm, name: e.target.value })
              }
              placeholder="Rahul"
            />
          </div>
          <div>
            <label>Role</label>
            <select
              value={userForm.role}
              onChange={(e) =>
                setUserForm({ ...userForm, role: e.target.value })
              }
            >
              <option value="viewer">viewer</option>
              <option value="analyst">analyst</option>
              <option value="admin">admin</option>
            </select>
          </div>
        </div>

        <button
          disabled={loading}
          onClick={() => callApi("/users", "POST", userForm)}
        >
          Create User
        </button>
      </div>

      <h2>Records</h2>
      <div className="section">
        <div className="row">
          <div>
            <label>Filter Type</label>
            <select
              value={filters.type}
              onChange={(e) => setFilters({ ...filters, type: e.target.value })}
            >
              <option value="">(all)</option>
              <option value="income">income</option>
              <option value="expense">expense</option>
            </select>
          </div>
          <div>
            <label>Filter Category (contains, case-insensitive)</label>
            <input
              value={filters.category}
              onChange={(e) =>
                setFilters({ ...filters, category: e.target.value })
              }
            />
          </div>
          <div>
            <label>Start Date</label>
            <input
              type="date"
              value={filters.start_date}
              onChange={(e) =>
                setFilters({ ...filters, start_date: e.target.value })
              }
            />
          </div>
          <div>
            <label>End Date</label>
            <input
              type="date"
              value={filters.end_date}
              onChange={(e) =>
                setFilters({ ...filters, end_date: e.target.value })
              }
            />
          </div>
        </div>

        <div className="actions">
          <button disabled={loading} onClick={handleGetRecords}>
            Get Records (With Filters)
          </button>
          <button disabled={loading} onClick={() => callApi("/records", "GET")}>
            Get All Records
          </button>
          <button disabled={loading} onClick={clearFilters}>
            Clear Filters
          </button>
        </div>

        <h2>Create Record</h2>
        <div className="row">
          <div>
            <label>User ID</label>
            <input
              value={recordForm.user_id}
              onChange={(e) =>
                setRecordForm({ ...recordForm, user_id: e.target.value })
              }
            />
          </div>
          <div>
            <label>Amount</label>
            <input
              value={recordForm.amount}
              onChange={(e) =>
                setRecordForm({ ...recordForm, amount: e.target.value })
              }
            />
          </div>
          <div>
            <label>Type</label>
            <select
              value={recordForm.type}
              onChange={(e) =>
                setRecordForm({ ...recordForm, type: e.target.value })
              }
            >
              <option value="income">income</option>
              <option value="expense">expense</option>
            </select>
          </div>
          <div>
            <label>Category</label>
            <input
              value={recordForm.category}
              onChange={(e) =>
                setRecordForm({ ...recordForm, category: e.target.value })
              }
            />
          </div>
          <div>
            <label>Date</label>
            <input
              type="date"
              value={recordForm.date}
              onChange={(e) =>
                setRecordForm({ ...recordForm, date: e.target.value })
              }
            />
          </div>
          <div>
            <label>Notes</label>
            <input
              value={recordForm.notes}
              onChange={(e) =>
                setRecordForm({ ...recordForm, notes: e.target.value })
              }
            />
          </div>
        </div>

        <button
          disabled={loading}
          onClick={() => callApi("/records", "POST", buildRecordCreateBody())}
        >
          Create Record
        </button>

        <h2>Update Record</h2>
        <div className="row">
          <div>
            <label>Record ID</label>
            <input
              value={updateId}
              onChange={(e) => setUpdateId(e.target.value)}
            />
          </div>
          <div>
            <label>User ID (optional)</label>
            <input
              value={updateForm.user_id}
              onChange={(e) =>
                setUpdateForm({ ...updateForm, user_id: e.target.value })
              }
            />
          </div>
          <div>
            <label>Amount (optional)</label>
            <input
              value={updateForm.amount}
              onChange={(e) =>
                setUpdateForm({ ...updateForm, amount: e.target.value })
              }
            />
          </div>
          <div>
            <label>Type (optional)</label>
            <select
              value={updateForm.type}
              onChange={(e) =>
                setUpdateForm({ ...updateForm, type: e.target.value })
              }
            >
              <option value="">(skip)</option>
              <option value="income">income</option>
              <option value="expense">expense</option>
            </select>
          </div>
          <div>
            <label>Category (optional)</label>
            <input
              value={updateForm.category}
              onChange={(e) =>
                setUpdateForm({ ...updateForm, category: e.target.value })
              }
            />
          </div>
          <div>
            <label>Date (optional)</label>
            <input
              type="date"
              value={updateForm.date}
              onChange={(e) =>
                setUpdateForm({ ...updateForm, date: e.target.value })
              }
            />
          </div>
          <div>
            <label>Notes (optional)</label>
            <input
              value={updateForm.notes}
              onChange={(e) =>
                setUpdateForm({ ...updateForm, notes: e.target.value })
              }
            />
          </div>
        </div>

        <button
          disabled={loading || !updateId.trim()}
          onClick={() =>
            callApi(`/records/${updateId}`, "PUT", buildRecordUpdateBody())
          }
        >
          Update Record
        </button>

        <h2>Delete Record</h2>
        <div className="row">
          <div>
            <label>Record ID</label>
            <input
              value={deleteId}
              onChange={(e) => setDeleteId(e.target.value)}
            />
          </div>
        </div>

        <button
          disabled={loading || !deleteId.trim()}
          onClick={() => callApi(`/records/${deleteId}`, "DELETE")}
        >
          Delete Record
        </button>
      </div>

      <h2>Last Response</h2>
      <pre className="output">{toJSON(output)}</pre>
    </main>
  );
}
