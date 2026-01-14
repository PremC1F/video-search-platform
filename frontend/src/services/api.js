import axios from 'axios';

const API_BASE_URL = '/api';

export const uploadVideo = async (file, onProgress) => {
  const formData = new FormData();
  formData.append('file', file);

  const response = await axios.post(`${API_BASE_URL}/upload`, formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
    onUploadProgress: (progressEvent) => {
      const percentCompleted = Math.round((progressEvent.loaded * 100) / progressEvent.total);
      if (onProgress) onProgress(percentCompleted);
    },
  });

  return response.data;
};

export const searchVideos = async (query, limit = 10) => {
  const response = await axios.post(`${API_BASE_URL}/search`, {
    query,
    limit,
  });
  return response.data;
};

export const deleteVideo = async (videoId) => {
  const response = await axios.delete(`${API_BASE_URL}/video/${videoId}`);
  return response.data;
};
