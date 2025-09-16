import { Pipe, PipeTransform } from '@angular/core';

@Pipe({
  name: 'dateFormat'
})
export class DateFormatPipe implements PipeTransform {

  transform(value: any, format: string = 'yyyy-MM-dd'): any {
    if (!value) return '';

    // 尝试将输入值转换为Date对象
    let date: Date;
    if (typeof value === 'string') {
      date = new Date(value);
    } else if (value instanceof Date) {
      date = value;
    } else if (typeof value === 'number') {
      date = new Date(value);
    } else {
      return value;
    }

    // 检查日期是否有效
    if (isNaN(date.getTime())) {
      return value;
    }

    // 根据指定格式返回日期字符串
    switch (format) {
      case 'yyyy-MM-dd':
        return date.getFullYear() + '-' + 
               this.padZero(date.getMonth() + 1) + '-' + 
               this.padZero(date.getDate());
      
      case 'dd/MM/yyyy':
        return this.padZero(date.getDate()) + '/' + 
               this.padZero(date.getMonth() + 1) + '/' + 
               date.getFullYear();
      
      case 'MM/dd/yyyy':
        return this.padZero(date.getMonth() + 1) + '/' + 
               this.padZero(date.getDate()) + '/' + 
               date.getFullYear();
      
      case 'full':
        return date.toLocaleDateString() + ' ' + 
               date.toLocaleTimeString();
      
      default:
        return date.toLocaleDateString();
    }
  }

  private padZero(num: number): string {
    return num < 10 ? '0' + num : num.toString();
  }
}