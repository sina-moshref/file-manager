import { useRef, useState } from "react";
import "../styles.css";

export default function FolderPicker() {
  const inputRef = useRef(null);
  const [absolutePath, setAbsolutePath] = useState("");
  const [folderName, setFolderName] = useState("");

  const handleClick = () => {
    inputRef.current?.click();
  };

  const handleFolderChange = (e) => {
    const files = e.target.files;
    if (files.length > 0) {
      const firstFile = files[0];
      const name = firstFile.webkitRelativePath.split("/")[0];
      setFolderName(name);

      // Suggest a path pattern to the user
      const suggestedPath = ``; // Adjust for OS
      setAbsolutePath(suggestedPath);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!absolutePath) {
      alert("Please enter the absolute path");
      return;
    }
    alert("data sent successfully!");

    await submitFolderPath(absolutePath, folderName);
  };

  const submitFolderPath = async (path, name) => {
    // Same fetch function as above
    try {
      const response = await fetch("http://localhost:5000/api/folder", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          absolutePath: path,
          folderName: name,
        }),
      });
      // ... handle response
    } catch (error) {
      console.error("Error:", error);
      alert("Failed to connect to server.");
    }
  };

  return (
    <div>
      <button onClick={handleClick} className="btn">
        + Select Folder
      </button>

      <input
        type="file"
        ref={inputRef}
        webkitdirectory="true"
        directory=""
        multiple
        hidden
        onChange={handleFolderChange}
      />

      <form onSubmit={handleSubmit} className="mt">
        <div>
          <label>Folder Name: </label>
          <input
            type="text"
            value={folderName}
            readOnly
            placeholder="Select a folder first"
          />
        </div>
        <div className="mt">
          <label>Absolute Path: </label>
          <input
            type="text"
            onChange={(e) => setAbsolutePath(e.target.value)}
            placeholder="enter folder path e.g. C:/Users/YourName/Projects/FolderName"
            style={{ width: "300px", margin: "5px" }}
          />
        </div>
        <button type="submit" className="btn">
          Process Folder
        </button>
      </form>
    </div>
  );
}
