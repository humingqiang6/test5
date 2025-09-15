#!/usr/bin/perl
use strict;
use warnings;

# 脚本功能：解析日志文件并统计错误次数
# 用法：perl script.pl <logfile>

# 检查命令行参数
my $logfile = $ARGV[0];
if (!$logfile) {
    die "错误: 请提供日志文件路径作为参数。\n用法: perl $0 <logfile>\n";
}

# 检查文件是否存在
unless (-e $logfile) {
    die "错误: 文件 '$logfile' 不存在。\n";
}

# 初始化错误计数器
my %error_counts = ();

# 打开文件进行读取
open(my $fh, '<', $logfile) or die "无法打开文件 '$logfile': $!";

# 逐行读取文件
while (my $line = <$fh>) {
    chomp $line;
    # 假设错误日志行包含关键字 "ERROR"
    if ($line =~ /ERROR/) {
        # 可以根据需要进一步解析错误类型
        # 这里简单地对所有ERROR进行计数
        $error_counts{'ERROR'}++;
    }
}

# 关闭文件
close($fh);

# 输出结果
print "日志文件 '$logfile' 中的错误统计:\n";
foreach my $error_type (sort keys %error_counts) {
    print "  $error_type: $error_counts{$error_type} 次\n";
}

# 将结果保存到输出文件
my $output_file = "error_report_" . int(rand(10000)) . ".txt";
open(my $out_fh, '>', $output_file) or die "无法创建输出文件 '$output_file': $!";
print $out_fh "日志文件 '$logfile' 中的错误统计:\n";
foreach my $error_type (sort keys %error_counts) {
    print $out_fh "$error_type: $error_counts{$error_type} 次\n";
}
close($out_fh);

print "统计结果已保存到 '$output_file'。\n";