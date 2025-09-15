import { Component, OnInit } from '@angular/core';
import { DataService00c5d736ef, DataItem } from './services/data-service-00c5d736ef';

@Component({
  selector: 'app-root',
  template: `
    <h1>Data from API</h1>
    <ul>
      <li *ngFor="let item of dataItems">
        {{ item.id }} - {{ item.name }}
      </li>
    </ul>
  `,
  styleUrls: ['./app.component.css']
})
export class AppComponent implements OnInit {
  dataItems: DataItem[] = [];

  constructor(private dataService: DataService00c5d736ef) {}

  ngOnInit(): void {
    this.dataService.getData().subscribe(
      (data) => {
        // Taking only first 5 items for display
        this.dataItems = data.slice(0, 5).map(item => ({
          id: item.id,
          name: item.title,
          description: item.body
        }));
      },
      (error) => {
        console.error('Error fetching data:', error);
      }
    );
  }
}