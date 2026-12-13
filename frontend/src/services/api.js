import axios from "axios";

// This creates a reusable Axios instance for communicating with Django.
const API = axios.create({
    baseURL: "http://127.0.0.1:8000/api/"
});

export default API;