import axios from 'axios'

const axiosLocal = axios.create({
  baseURL: 'http://localhost:5000',
  // baseURL: 'http://62.234.70.182:5000',
  // baseURL: '/api',
  timeout: 120000
})

export default axiosLocal
