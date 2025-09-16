# 使用 Ruby 块遍历数组并打印每个元素

# 定义一个示例数组
my_array = ["苹果", "香蕉", "橙子", "葡萄", "草莓"]

# 使用 each 方法遍历数组
puts "遍历数组并打印每个元素:"
my_array.each do |element|
  puts element
end

puts "\n--- 分隔线 ---\n"

# 使用 each_with_index 方法遍历数组并打印索引和元素
puts "遍历数组并打印索引和元素:"
my_array.each_with_index do |element, index|
  puts "索引 #{index}: #{element}"
end