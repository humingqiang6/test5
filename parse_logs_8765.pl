#!/usr/bin/perl
use strict;
use warnings;

# 脚本功能：解析日志文件，统计关键词 'ERROR' 出现的次数，并将结果输出到指定文件。

# 定义日志文件和输出文件
my $log_file = 'app.log';
my $output_file = 'error_report.txt';

# 初始化错误计数器
my $error_count = 0;

# 打开日志文件进行读取
open(my $fh, '<', $log_file) or die "Cannot open $log_file: $!";

# 逐行读取日志文件
while (my $line = <$fh>) {
    # 如果行中包含 'ERROR'，则计数器加一
    if ($line =~ /ERROR/) {
        $error_count++;
    }
}

# 关闭日志文件
close($fh);

# 打开输出文件进行写入
open(my $out_fh, '>', $output_file) or die "Cannot open $output_file: $!";

# 将统计结果写入输出文件
print $out_fh "Total number of errors found: $error_count\n";

# 关闭输出文件
close($out_fh);

print "Error analysis complete. Report saved to $output_file.\n";