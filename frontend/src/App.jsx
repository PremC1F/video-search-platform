import { useState } from 'react';
import VideoUpload from './components/VideoUpload';
import SearchBar from './components/SearchBar';
import ResultsDisplay from './components/ResultsDisplay';
import { searchVideos } from './services/api';
import './App.css';

export default function App() {
  const [results, setResults] = useState([]);
  const [uploadedVideos, setUploadedVideos] = useState([]);

  const handleUploadComplete = (data) => {
    setUploadedVideos([...uploadedVideos, data]);
    alert(`Video processed: ${data.scenes_detected} scenes detected`);
  };

  const handleSearch = async (query) => {
    try {
      const searchResults = await searchVideos(query, 10);
      setResults(searchResults);
    } catch (error) {
      alert('Search failed: ' + error.message);
    }
  };

  return (
    <div className="app">
      <header>
        <h1>Video Search Platform</h1>
      </header>
      <main>
        <section className="upload-section">
          <h2>Upload Video</h2>
          <VideoUpload onUploadComplete={handleUploadComplete} />
        </section>
        <section className="search-section">
          <h2>Search Scenes</h2>
          <SearchBar onSearch={handleSearch} />
          <ResultsDisplay results={results} />
        </section>
      </main>
    </div>
  );
}
