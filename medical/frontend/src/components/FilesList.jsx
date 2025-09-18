// FolderList.js
import { useState, useEffect } from "react";
import "../styles.css";

export default function FolderList() {
  const [folders, setFolders] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [clearing, setClearing] = useState(false);

  const fetchFolders = async () => {
    try {
      setLoading(true);
      const response = await fetch("http://localhost:5000/api/folders");

      if (!response.ok) {
        throw new Error("Failed to fetch data");
      }

      const data = await response.json();
      setFolders(data);
      setError(null);
    } catch (err) {
      setError(err.message);
      console.error("Error fetching folders:", err);
    } finally {
      setLoading(false);
    }
  };

  const clearDatabase = async () => {
    // Confirm before clearing
    if (
      !window.confirm(
        "⚠️ Are you sure you want to clear the entire database? This action cannot be undone!"
      )
    ) {
      return;
    }

    try {
      setClearing(true);
      const response = await fetch("http://localhost:5000/api/clear-db", {
        method: "DELETE",
      });

      if (!response.ok) {
        throw new Error("Failed to clear database");
      }

      const result = await response.json();
      alert(result.message);

      // Refresh the folder list to show it's empty
      fetchFolders();
    } catch (err) {
      setError(err.message);
      console.error("Error clearing database:", err);
      alert("Error clearing database: " + err.message);
    } finally {
      setClearing(false);
    }
  };

  useEffect(() => {
    fetchFolders();
  }, []);

  if (loading) return <div className="loading">Loading folders...</div>;
  if (error) return <div className="error">Error: {error}</div>;

  return (
    <div id="select" className="folder-list">
      <div className="section-header">
        <h2>📁 Stored Folders</h2>
        <div className="action-buttons">
          <button
            onClick={fetchFolders}
            className="btn refresh-btn"
            disabled={clearing}
          >
            🔄 Refreshh
          </button>
        </div>
      </div>

      {folders.length === 0 ? (
        <p className="empty-state">
          No folders stored yet. Upload a folder to get started!
        </p>
      ) : (
        <div className="folders-container">
          {folders.map((folder) => (
            <div key={folder.id} className="folder-card">
              <h3>{folder.name}</h3>
              <p className="file-count">{folder.file_count} files</p>

              <div className="files-list">
                <h4>Files:</h4>
                <ul>
                  {folder.files.slice(0, 5).map((file, index) => (
                    <li key={index} className="file-item">
                      📄 {file}
                    </li>
                  ))}
                  {folder.files.length > 5 && (
                    <li className="more-files">
                      ... and {folder.files.length - 5} more files
                    </li>
                  )}
                </ul>
              </div>
            </div>
          ))}
        </div>
      )}
      <button
        onClick={clearDatabase}
        className="btn clear-btn"
        disabled={clearing || folders.length === 0}
        title="Delete all folders and files"
      >
        {clearing ? "⏳ Clearing..." : "🗑️ Clear Database"}
      </button>
    </div>
  );
}
