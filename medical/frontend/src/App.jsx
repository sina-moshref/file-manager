import "./styles.css";
import FileList from "./components/FilesList";
import SelectFolder from "./components/Selectfolder";
export default function FolderPicker() {
  return (
    <div className="container">
      <SelectFolder />
      <FileList />
    </div>
  );
}
