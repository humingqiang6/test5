import { Pipe, PipeTransform } from '@angular/core';

@Pipe({
  name: 'dateFormat'
})
export class DateFormatPipe implements PipeTransform {

  transform(value: any, format: string = 'yyyy-MM-dd'): any {
    if (!value) return '';

    // Convert input to Date object if it's not already
    const date = new Date(value);
    
    // Check if date is valid
    if (isNaN(date.getTime())) {
      return value;
    }

    // Format the date based on the format string
    switch (format) {
      case 'yyyy-MM-dd':
        return date.toISOString().split('T')[0];
      
      case 'dd/MM/yyyy':
        const day = String(date.getDate()).padStart(2, '0');
        const month = String(date.getMonth() + 1).padStart(2, '0');
        const year = date.getFullYear();
        return `${day}/${month}/${year}`;
      
      case 'MM/dd/yyyy':
        const monthUS = String(date.getMonth() + 1).padStart(2, '0');
        const dayUS = String(date.getDate()).padStart(2, '0');
        const yearUS = date.getFullYear();
        return `${monthUS}/${dayUS}/${yearUS}`;
      
      case 'full':
        return date.toLocaleDateString('en-US', { 
          weekday: 'long', 
          year: 'numeric', 
          month: 'long', 
          day: 'numeric' 
        });
        
      default:
        return date.toISOString().split('T')[0];
    }
  }
}