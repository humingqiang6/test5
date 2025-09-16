import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

export interface DataServiceResponse {
  // Define the structure of your API response here
  id: number;
  name: string;
  // Add other properties as needed
}

@Injectable({
  providedIn: 'root'
})
export class DataFetchService {
  private apiUrl = 'https://jsonplaceholder.typicode.com/users'; // Example API

  constructor(private http: HttpClient) { }

  getData(): Observable<DataServiceResponse[]> {
    return this.http.get<DataServiceResponse[]>(this.apiUrl);
  }

  getDataById(id: number): Observable<DataServiceResponse> {
    const url = `${this.apiUrl}/${id}`;
    return this.http.get<DataServiceResponse>(url);
  }
}