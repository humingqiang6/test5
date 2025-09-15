import { Component, Input } from '@angular/core';

export interface UserProfile {
  id: number;
  name: string;
  email: string;
  avatarUrl?: string;
  bio?: string;
  joinDate?: string;
}

@Component({
  selector: 'app-user-profile',
  template: `
    <div class="user-profile" *ngIf="user">
      <div class="profile-header">
        <img *ngIf="user.avatarUrl" [src]="user.avatarUrl" alt="{{user.name}}" class="avatar">
        <div class="user-info">
          <h2>{{ user.name }}</h2>
          <p class="email">{{ user.email }}</p>
          <p class="join-date" *ngIf="user.joinDate">Member since: {{ user.joinDate | date }}</p>
        </div>
      </div>
      <div class="profile-body" *ngIf="user.bio">
        <h3>About</h3>
        <p>{{ user.bio }}</p>
      </div>
    </div>
  `,
  styles: [`
    .user-profile {
      border: 1px solid #ddd;
      border-radius: 8px;
      padding: 16px;
      max-width: 400px;
      font-family: Arial, sans-serif;
    }
    
    .profile-header {
      display: flex;
      align-items: center;
      margin-bottom: 16px;
    }
    
    .avatar {
      width: 64px;
      height: 64px;
      border-radius: 50%;
      margin-right: 16px;
      object-fit: cover;
    }
    
    .user-info h2 {
      margin: 0 0 8px 0;
      color: #333;
    }
    
    .email {
      color: #666;
      margin: 0 0 4px 0;
    }
    
    .join-date {
      color: #999;
      font-size: 0.9em;
      margin: 0;
    }
    
    .profile-body h3 {
      margin: 0 0 8px 0;
      color: #333;
    }
    
    .profile-body p {
      margin: 0;
      color: #555;
      line-height: 1.4;
    }
  `]
})
export class UserProfileComponent {
  @Input() user: UserProfile | null = null;
}