public class Student756 {
    // 学生属性
    private String name;
    private int age;
    private String studentId;
    private String major;
    private double gpa;

    // 构造函数
    public Student756(String name, int age, String studentId, String major, double gpa) {
        this.name = name;
        this.age = age;
        this.studentId = studentId;
        this.major = major;
        this.gpa = gpa;
    }

    // 默认构造函数
    public Student756() {
        this.name = "";
        this.age = 0;
        this.studentId = "";
        this.major = "";
        this.gpa = 0.0;
    }

    // 获取学生姓名
    public String getName() {
        return name;
    }

    // 设置学生姓名
    public void setName(String name) {
        this.name = name;
    }

    // 获取学生年龄
    public int getAge() {
        return age;
    }

    // 设置学生年龄
    public void setAge(int age) {
        if (age > 0) {
            this.age = age;
        }
    }

    // 获取学生ID
    public String getStudentId() {
        return studentId;
    }

    // 设置学生ID
    public void setStudentId(String studentId) {
        this.studentId = studentId;
    }

    // 获取专业
    public String getMajor() {
        return major;
    }

    // 设置专业
    public void setMajor(String major) {
        this.major = major;
    }

    // 获取GPA
    public double getGpa() {
        return gpa;
    }

    // 设置GPA
    public void setGpa(double gpa) {
        if (gpa >= 0.0 && gpa <= 4.0) {
            this.gpa = gpa;
        }
    }

    // 显示学生信息
    public void displayInfo() {
        System.out.println("学生姓名: " + name);
        System.out.println("年龄: " + age);
        System.out.println("学号: " + studentId);
        System.out.println("专业: " + major);
        System.out.println("GPA: " + gpa);
    }

    // 判断是否优秀学生 (GPA >= 3.5)
    public boolean isExcellentStudent() {
        return gpa >= 3.5;
    }

    // 主方法，用于测试
    public static void main(String[] args) {
        // 创建学生对象
        Student756 student = new Student756("张三", 20, "2023001", "计算机科学", 3.8);
        
        // 显示学生信息
        student.displayInfo();
        
        // 判断是否为优秀学生
        if (student.isExcellentStudent()) {
            System.out.println(student.getName() + " 是优秀学生");
        } else {
            System.out.println(student.getName() + " 不是优秀学生");
        }
        
        // 测试setter和getter方法
        student.setGpa(3.2);
        System.out.println("更新后的GPA: " + student.getGpa());
    }
}