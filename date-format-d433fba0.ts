import { Pipe, PipeTransform } from '@angular/core';

@Pipe({
  name: 'dateFormat'
})
export class DateFormatPipe implements PipeTransform {

  transform(value: any, format?: string): string {
    if (!value) return '';
    
    const date = new Date(value);
    if (isNaN(date.getTime())) return value;
    
    // Default format: YYYY-MM-DD
    if (!format || format === 'short') {
      return date.getFullYear() + '-' + 
             this.padZero(date.getMonth() + 1) + '-' + 
             this.padZero(date.getDate());
    }
    
    // Extended format: YYYY-MM-DD HH:mm:ss
    if (format === 'long') {
      return date.getFullYear() + '-' + 
             this.padZero(date.getMonth() + 1) + '-' + 
             this.padZero(date.getDate()) + ' ' +
             this.padZero(date.getHours()) + ':' + 
             this.padZero(date.getMinutes()) + ':' + 
             this.padZero(date.getSeconds());
    }
    
    // Custom implementation could be extended here
    // For more advanced formatting, consider using Angular's DatePipe
    
    return date.toString();
  }
  
  private padZero(num: number): string {
    return num < 10 ? '0' + num : num.toString();
  }
}